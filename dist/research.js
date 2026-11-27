window.RESEARCH_HTML = `
<details>
  <summary>How to measure a 90-day return</summary>
  <p><strong>May 2026 cohort.</strong> Start with each customer’s first completed booking in May, even if they had booked in earlier months. Include the customer once if that booking was in a core category. Exclude InstaHelp anchors. Follow each anchor for its full 90 days.</p>
  <p><strong>Numerator.</strong> Count customers who complete at least one later booking in any category after their anchor and within 90 days of it. Exclude redos, warranty claims and bookings ending in a refund. Divide by eligible customers. Multiple returns count once.</p>
  <p><strong>What to investigate.</strong> Ask about the first qualifying return or, for someone who did not return, each household service need since the anchor. At customer level, measure the following nested shares within the same 90-day window.</p>
  <ol>
    <li><strong>A need arose.</strong> What needed doing, and when? Seasonal AC servicing and an urgent plumbing repair can have very different timelines.</li>
    <li><strong>Urban Company entered consideration.</strong> Of customers with a need, how many considered the app for at least one need? Record alternatives such as a regular local provider, a neighbour’s referral or doing it themselves.</li>
    <li><strong>A booking was placed.</strong> Of those considering the app, how many booked? Ask what they checked before choosing, including available slots, prior issue status and what the quoted amount covered.</li>
    <li><strong>A qualifying service was completed.</strong> Of those who booked, how many reached a qualifying completion within the window? Record cancellations, reschedules, refunds and waiting past day 90 separately.</li>
  </ol>
  <p>Multiplying the four conditional shares gives the return rate when all qualifying completions follow these stages. A customer can have several needs. Count that customer once per stage. Interviews can reconstruct individual paths. Estimating a population rate requires a representative cohort or permissioned booking records.</p>
</details>
<details>
  <summary>Research plan for returners and non-returners</summary>
  <p><strong>Recruitment pending.</strong> Recruit six household service decision-makers in India whose first completed core booking in their anchor month was 91–180 days ago and whose household subsequently needed another service. Include three who completed a qualifying return within 90 days and three who did not. Cover at least two anchor categories. For the “no further need” branch, use a separate screener tally including eligible people who did not enter the interviews.</p>
  <p><strong>30-minute conversation.</strong> Obtain consent for anonymous notes. Use a respondent code. Collect self-reported month or elapsed time, category, approximate lifetime number of UC bookings, city, household type and discovery channel. Skip any detail the participant declines. Request no screenshots, invoices, addresses, phone numbers or other personal documents.</p>
  <ol>
    <li>“Take me back to the day you decided to book. What was happening at home? How did you find the app and what else did you consider?”</li>
    <li>“Walk me through the moment the service ended. What happened next? Was there anything you expected to happen afterwards?”</li>
    <li>“What else needed doing in the next three months, including jobs you put off? For each one, what did you do first? Who did you ask and what did you choose?”</li>
    <li>“Tell me about the next time you considered or used UC. What influenced the decision? Did the booking finish, and was it a revisit, warranty job or refund?”</li>
    <li>“Which jobs do you usually plan and which do you leave until something happens? What, if anything, could have helped with that particular decision?”</li>
  </ol>
  <p>Build one timeline per person. Compare returners and non-returners on need timing, UC consideration, choice and completion. Keep contradictions and record exact words only with consent. Six interviews can test the mechanism and expose exceptions. They cannot estimate its prevalence.</p>
</details>
<details>
  <summary>How to interpret the evidence</summary>
  <p>App-store authors select themselves. Compare sources and star bands separately, and read positive and unassigned reviews alongside complaints. Shares describe the collected comments. The available store feeds do not constitute a random sample of all bookings.</p>
  <p>People who quietly choose a local provider or never need another service may leave no public trace. Recruit them through a neutral household screener independent of the review feeds. Keep “no need”, “chose another provider” and “attempted UC but could not complete” distinct.</p>
  <p>Compare category, city, household and discovery channel only when respondents supply them. Record missing fields as unknown. Reviews without dated booking histories cannot establish eligibility or a verified 90-day return.</p>
</details>
`;
window.RESEARCH_HTML = `
<details open>
  <summary>Opportunity to investigate · Confidence in the next repair</summary>
  <p>Two reviewers describe taking a repair elsewhere after questioning the diagnosis or estimate. One sought a second opinion for a washing machine. The other reports cancelling an estimate and having the work done locally. These accounts place the decision between considering UC and completing the service.</p>
  <p><strong>Working hypothesis.</strong> Households with a recent repair may need a clearer explanation of the work and a way to revisit it when the next problem arises. Compare appliance repair and plumbing households. Ask what information changed the decision, whether a trusted local contact already existed and whether another need arose at all.</p>
  <p>Both accounts surfaced through a targeted search for local alternatives. They identify a mechanism worth testing. Its frequency, the customers’ anchor eligibility and its effect on 90-day return remain unknown.</p>
  <p><small>Evidence IDs · 35a65546404f5c29 · 3aa09624de564dec</small></p>
</details>
` + window.RESEARCH_HTML + `
<details>
  <summary>AI evidence log · Original storefront pilot</summary>
  <p><strong>Original 2,000-review pilot.</strong> The audit below used the earlier ten-theme taxonomy. The expanded corpus uses twelve themes and retains supplied Reddit tags. The pilot agreement applies only to the original check.</p><p><strong>Pilot production pass.</strong> The classifier embeds review passages and compares them with analyst-written examples of the ten issues and generic reactions. One review receives its strongest qualifying label. Weak matches stay unassigned. The final-amount flag uses a separate wording rule and can overlap any cluster.</p>
  <p><strong>Second reading.</strong> An AI reviewer read 12 texts with their production labels hidden. Within each store and each star band (1–2, 3, 4–5), take the two smallest anonymised review IDs in alphabetical order. Apply the ten issue definitions, pick one primary issue and leave generic comments unassigned.</p>
  <p><strong>8 of 12 labels agreed.</strong> Seven agreements were unassigned. Both passes labelled an explicit added helper charge as unclear pricing. Four disagreements were possible misses in the automated unassigned bucket.</p>
  <ul>
    <li><code>003d35c66b30efae</code> · Unresolved issue. The writer describes following up for four months about an unusable purifier.</li>
    <li><code>00f77aeac0e11bb9</code> · Poor service quality. The writer attributes damage to an AC panel and casing to the visit. Careless behaviour is also a plausible label.</li>
    <li><code>0145a3bde59e94e7</code> · Unhelpful AI support. Repeated attempts were needed to explain the request before the writer obtained assistance.</li>
    <li><code>0126f7a2e146160d</code> · Unclear pricing. A repeat user questions the amount charged and proposes an explanation based on ratings. That explanation is the author’s belief.</li>
  </ul>
  <p>The sample deliberately represents both stores and every star band equally. The agreement fraction is descriptive and includes a large unassigned group. There is no human gold standard. Pricing examples include InstaHelp discussions, which can appear in public feedback even though InstaHelp is excluded from cohort anchors.</p>
  <p><strong>Next check.</strong> Have two human coders independently inspect examples from every cluster and the unassigned bucket. Track missed themes, multi-issue reviews and unsupported demographic or return claims before using prevalence to prioritise product work.</p>
</details>
`;
