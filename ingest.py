"""Refresh the India storefront snapshot. Dependencies: requests, google-play-scraper,
sentence-transformers, torch, numpy. No account, private pages or API key required.
Run from any directory with python ingest.py. Model is downloaded on first use.
"""
import hashlib
import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import requests
from google_play_scraper import reviews, Sort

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
NEGATORS = ["My service was excellent. Nice work. Good service.", "The professional was polite and arrived on time. Happy with the experience.",
            "Very bad experience. Worst app and terrible service.", "The app is easy to use.", "Prices are very expensive. Too costly.",
            "A convenient platform to book household services.", "Thank you, great job!"]
SURPRISE = re.compile(r"(?:hidden|undisclosed|unexpected|surpris\w*)\s+(?:fee|cost|price|amount|charg)|(?:charg\w*|bill\w*|price|cost|amount).{0,45}(?:more|higher|different|double).{0,24}(?:than|quote|estimat|expect|shown)|(?:quote|estimat|shown).{0,65}(?:higher|double|extra|more than)",re.I)
def clean(s):
    s = re.sub(r"https?://\S+|www\.\S+|[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", "[redacted]", s)
    s = re.sub(r"(?<!\w)(?:\+?91[\s-]?)?(?:\d[\s()-]?){10,}(?!\w)", "[redacted]", s)
    return re.sub(r"(?i)(\b(?:booking|order|ticket|complaint)\s*(?:id|no\.?|number|#)\s*[:#-]?\s*)[a-z0-9-]*\d[a-z0-9-]{3,}",r"\1[redacted]",s).strip()

def apple_page(page):
    u=f"https://itunes.apple.com/in/rss/customerreviews/page={page}/id={APPLE}/sortby=mostrecent/json"
    r=requests.get(u,timeout=30)
    r.raise_for_status()
    return [("App Store", e["id"]["label"], e["updated"]["label"][:10], int(e["im:rating"]["label"]), e["content"]["label"])
            for e in r.json()["feed"].get("entry",[]) if "im:rating" in e]

def gather():
    rows, _ = reviews(PLAY, lang="en", country="in", sort=Sort.NEWEST, count=1500)
    out=[("Google Play",r["reviewId"],r["at"].date().isoformat(),r["score"],r["content"] or "") for r in rows]
    with ThreadPoolExecutor(max_workers=4) as pool:
        for page in pool.map(apple_page,range(1,11)):
            out.extend(page)
    return out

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
        matches=np.where(cats[:,:10] >= cats[:,10,None]+0.035,cats[:,:10],0).max(axis=0)
        labels.append(int(matches.argmax()+1) if matches.max()>=0.48 else 0)
    return labels

def main():
    seen=set()
    result=[]
    for source,store_id,date,stars,body in gather():
        rid=hashlib.sha256((source+store_id).encode()).hexdigest()[:16]
        if rid in seen:
            continue
        seen.add(rid)
        text=clean(body)
        if text:
            result.append(dict(id=rid,date=date,stars=stars,text=text,source=source,surprise=bool(SURPRISE.search(text))))
    labels=classify([r["text"] for r in result])
    for r,label in zip(result,labels):
        r["cluster"]=label
    corpus=dict(reviews=result,posted=len(seen),sources=SOURCES, collected=datetime.now(timezone.utc).date().isoformat(),
                model="sentence-transformers/all-MiniLM-L6-v2",threshold=0.48,
                sourceCounts=dict(Counter(r["source"] for r in result)))
    OUT.write_text("window.CORPUS="+json.dumps(corpus,ensure_ascii=False,separators=(",",":"))+";\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in corpus.items() if k!="reviews"}),dict(Counter(labels)))
if __name__=="__main__":
    main()
