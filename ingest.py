"""Import full Apple and Play CSV exports alongside the supplied Reddit SQLite and CSVs.
Run python ingest.py --help for arguments. Requires numpy, torch and sentence-transformers.
"""
import hashlib
import json
import re
from collections import Counter


from pathlib import Path

import numpy as np
import argparse
import csv
import sqlite3


OUT = Path(__file__).resolve().parent / "dist" / "data.js"
APPLE = "1032480595"
PLAY = "com.urbanclap.urbanclap"
SOURCES = {"App Store": f"https://apps.apple.com/in/app/id{APPLE}?see-all=reviews",
           "Google Play": f"https://play.google.com/store/apps/details?id={PLAY}&hl=en&gl=IN"}
# Anchors are analyst-authored descriptions, never included in the review corpus.
ANCHORS = [
    ["My appointment was cancelled by the service partner at the last minute without telling me.", "They cancelled a confirmed service without my consent and asked me to cancel."],
    ["The professional arrived hours late after the scheduled appointment.", "Booked a service and nobody showed up. The technician never came."],
    ["The cleaning was incomplete and the house was still dirty. Very poor quality of work.", "The repair failed and the appliance stopped working again.", "Bad haircut or facial, salon service was done poorly."],
    ["Chatbot gives automated answers repeatedly with no human support available.", "Cannot speak to a human customer support agent, only a bot."],
    ["The refund is delayed and I still haven't got my money back.", "Only a partial refund was given for the failed service."],
    ["I was charged a cancellation fee even though the professional cancelled.", "They deducted a penalty for cancelling a booking."],
    ["The final bill was much higher than the price shown at booking.", "Hidden charges and unexpected additional costs were added to the estimate."],
    ["My complaint was closed without any resolution. Multiple follow ups and the issue is still unresolved.", "I have been complaining and chasing support for days but nothing is resolved."],
    ["I cannot find appointment slots or schedule a revisit on the app.", "Unable to schedule another booking because the available slot disappears or booking fails."],
    ["The service partner was rude and behaved unprofessionally.", "The professional was disrespectful, unhygienic and careless with belongings."]
]
ANCHORS.extend([
    ["Someone else showed up using the assigned professional's identity.", "They marked the job as completed even though no work was done.", "I felt unsafe during the visit or suspected identity fraud."],
    ["They denied warranty coverage for my repair.", "The after-sales warranty policy did not cover a repeat failure."]
])
NEGATORS = ["My service was excellent. Nice work. Good service.", "The professional was polite and arrived on time. Happy with the experience.",
            "Very bad experience. Worst app and terrible service.", "The app is easy to use.", "Prices are very expensive. Too costly.",
            "A convenient platform to book household services.", "Thank you, great job!"]
SURPRISE = re.compile(r"(?:hidden|undisclosed|unexpected|surpris\w*)\s+(?:fee|cost|price|amount|charg)|(?:charg\w*|bill\w*|price|cost|amount).{0,45}(?:more|higher|different|double).{0,24}(?:than|quote|estimat|expect|shown)|(?:quote|estimat|shown).{0,65}(?:higher|double|extra|more than)",re.I)
def clean(s):
    s = re.sub(r"https?://\S+|www\.\S+|[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", "[redacted]", s)
    s = re.sub(r"(?<!\w)(?:\+?91[\s-]?)?(?:\d[\s()-]?){10,}(?!\w)", "[redacted]", s)
    return re.sub(r"(?i)(\b(?:booking|order|ticket|complaint)\s*(?:id|no\.?|number|#)\s*[:#-]?\s*)[a-z0-9-]*\d[a-z0-9-]{3,}",r"\1[redacted]",s).strip()

def classify(texts):
    import torch
    from sentence_transformers import SentenceTransformer
    torch.set_num_threads(4)
    model=SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2",device="cpu")
    anchors=[p for group in ANCHORS for p in group]+NEGATORS
    vec=model.encode(anchors,normalize_embeddings=True)
    # Classify short passages so a long review can describe several distinct issues.
    chunks=[[part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+",t) if len(part.strip())>=8] or [t] for t in texts]
    flat=[p for group in chunks for p in group]
    sims=model.encode(flat,batch_size=48,normalize_embeddings=True) @ vec.T
    bounds=np.cumsum([0]+[len(g) for g in ANCHORS]+[len(NEGATORS)])
    labels=[]
    offset=0
    for group in chunks:
        score=sims[offset:offset+len(group)]
        offset+=len(group)
        cats=np.column_stack([score[:,a:b].max(axis=1) for a,b in zip(bounds,bounds[1:])])
        # Filter generic praise/complaints at passage level and abstain on weak similarity.
        matches=np.where(cats[:,:-1] >= cats[:,-1,None]+0.035,cats[:,:-1],0).max(axis=0)
        labels.append(int(matches.argmax()+1) if matches.max()>=0.48 else 0)
    return labels

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def reddit_records(directory):
    prefix = "urban_company_india_reddit_"
    conversations = read_csv(directory / (prefix + "conversations.csv"))
    totals = read_csv(directory / (prefix + "theme_counts.csv"))
    with sqlite3.connect((directory / (prefix + "research.sqlite")).resolve().as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        stored = [dict(row) for row in db.execute("SELECT * FROM conversations ORDER BY id")]
        db_counts = {row["theme"]: row["conversation_count"] for row in db.execute("SELECT * FROM theme_counts")}
    if stored != sorted(conversations, key=lambda r: r["id"]):
        raise ValueError("Reddit database and conversation export disagree")
    topics = [row["theme"] for row in totals]
    source_counts = {r["theme"]: int(r["conversation_count"]) for r in totals}
    mentions = Counter(t for r in stored for t in set(r["themes"].split("|")))
    if db_counts != source_counts or any(mentions[t] != count for t, count in source_counts.items()):
        raise ValueError("Reddit theme totals disagree with individual records")
    result = []
    for row in stored:
        themes = [topics.index(t) + 1 for t in row["themes"].split("|")]
        result.append(dict(id=row["id"], source="Reddit", date=row["date"], stars=None,
            title=clean(row["title"]), text=clean(row["evidence"]), reason=clean(row["main_reason"]),
            outcome=clean(row["reported_outcome"]), notes=clean(row["notes"]), service=row["service"],
            city=row["city"], subreddit=row["subreddit"], scope=row["india_scope"], url=row["url"],
            themes=themes, surprise=False))
    return result, topics


def main():
    parser = argparse.ArgumentParser(description="Merge complete storefront CSVs and verified Reddit exports into the dashboard.")
    parser.add_argument("apple_csv", type=Path)
    parser.add_argument("play_csv", type=Path)
    parser.add_argument("reddit_directory", type=Path)
    parser.add_argument("--baseline", type=Path, default=OUT,
                        help="Existing dashboard data.js, used to retain earlier storefront records")
    args = parser.parse_args()
    old = json.loads(args.baseline.read_text(encoding="utf-8-sig").split("=", 1)[1].strip().rstrip(";"))
    records = {r["id"]: r for r in old["reviews"] if r["source"] != "Reddit"}
    for source, path in [("App Store", args.apple_csv), ("Google Play", args.play_csv)]:
        apple = source == "App Store"
        for row in read_csv(path):
            if not row["reviewId"]:
                raise ValueError("Missing review ID")
            rid = hashlib.sha256((source + row["reviewId"]).encode()).hexdigest()[:16]
            body = clean(row["text" if apple else "content"])
            stars = int(row["rating" if apple else "score"])
            if not 1 <= stars <= 5:
                raise ValueError("Invalid star rating")
            r = dict(id=rid, source=source, date=row["date" if apple else "at"][:10],
                     text=body, stars=stars, votes=int(row["helpfulness/helpful" if apple else "thumbsUpCount"]))
            if apple:
                r["title"] = clean(row["title"])
            else:
                r["replied"] = bool(row["replyContent"].strip())
            records[rid] = r
    app_rows = list(records.values())
    passages = [(r.get("title", "") + ". " if r.get("title") else "") + r["text"] for r in app_rows]
    for r, label, passage in zip(app_rows, classify(passages), passages):
        r["cluster"] = label
        r["themes"] = [label] if label else []
        r["surprise"] = bool(SURPRISE.search(passage))
    reddit, topics = reddit_records(args.reddit_directory)
    rows = app_rows + reddit
    result = dict(reviews=rows, posted=len(rows), topics=topics, model="sentence-transformers/all-MiniLM-L6-v2",
                  threshold=0.48, sources={**SOURCES, "Reddit": "https://www.reddit.com/"})
    target = OUT.with_suffix(".tmp")
    target.write_text("window.CORPUS=" + json.dumps(result, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    target.replace(OUT)
    print(dict(Counter(r["source"] for r in rows)))


if __name__ == "__main__":
    main()
