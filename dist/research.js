window.RESEARCH_HTML = `
<details>
  <summary>How to measure a 90-day return</summary>
  <p><strong>Start point.</strong> Pick customers whose first completed core service in May is their starting booking. Count each customer once. Do not use InstaHelp as the starting booking. Then look at what happens in the next 90 days.</p>
  <p><strong>What counts as a return.</strong> A customer returns if they complete one later booking within 90 days. Do not count redos, warranty jobs or refunded bookings. Even if a customer books many times, they count once.</p>
  <p><strong>What we need to learn.</strong> For each customer, find out where their journey stopped in the same 90-day period.</p>
  <ol>
    <li><strong>A need came up.</strong> Did they need another home service, and when?</li>
    <li><strong>They considered Urban Company.</strong> Did the app come to mind, or did they choose a local person, referral or another option?</li>
    <li><strong>They placed a booking.</strong> If they considered UC, did they book? Check price, service details, time slots and earlier issues.</li>
    <li><strong>The service was completed.</strong> If they booked, was it finished within 90 days? Keep cancellations, refunds and reschedules separate.</li>
  </ol>
  <p>These four steps show why two non-returners may be very different: one may have had no new need, while another may have chosen a local provider. Interviews explain the path. Booking data is needed to measure the true return rate for all customers.</p>
</details>
<details>
  <summary>Research plan for returners and non-returners</summary>
  <p><strong>Who to speak to.</strong> Interview six household decision-makers in India: three people who completed another UC booking within 90 days and three who did not. Include at least two service types. Also keep a separate count of people who simply had no new service need.</p>
  <p><strong>How to keep it safe.</strong> Have a 30-minute conversation, take anonymous notes and use a participant code. Ask only what the person is comfortable sharing. Do not ask for invoices, screenshots, addresses, phone numbers or other personal documents.</p>
  <ol>
    <li>Why did you book Urban Company the first time? What other options did you think about?</li>
    <li>What happened after the service ended? Were you happy with it?</li>
    <li>What other home-service needs came up in the next three months? What did you do for each one?</li>
    <li>Did you think about using Urban Company again? Why did you return or choose something else?</li>
    <li>What would have made that next decision easier?</li>
  </ol>
  <p>Make one simple timeline for each person: first booking, next need, option chosen and result. Compare returners and non-returners. Six interviews help us understand why things happen, but they cannot tell us how common a problem is.</p>
</details>
<details>
  <summary>How to interpret the evidence</summary>
  <p>Reviews show what some people chose to share. They do not represent every Urban Company customer. Read positive, neutral and unassigned reviews as well as complaints.</p>
  <p>Public feedback misses people who quietly chose a local provider or had no need for another service. Keep these three groups separate: no new need, chose another provider, and tried UC but could not finish the booking.</p>
  <p>Only compare city, category or household type when the customer shared that information. Leave missing details as unknown. Reviews alone cannot prove that someone returned within 90 days.</p>
</details>
`;
window.RESEARCH_HTML = `
<details open>
  <summary>Opportunity to investigate · Confidence in the next repair</summary>
  <p>Two customers questioned a repair diagnosis or price, then used someone else. One asked for another opinion on a washing machine. The other cancelled the estimate and used a local repair person.</p>
  <p><strong>Idea to test.</strong> Customers may feel more confident if UC clearly explains the problem, the work needed and the price. Compare appliance-repair and plumbing customers. Ask what changed their mind and whether they already trusted a local provider.</p>
  <p>These are only two examples. They show a useful question to test, not proof that this happens often or reduces 90-day return.</p>
  <p><small>Evidence IDs · 35a65546404f5c29 · 3aa09624de564dec</small></p>
</details>
` + window.RESEARCH_HTML + `
<details>
  <summary>AI evidence log · Original storefront pilot</summary>
  <p><strong>What this pilot checked.</strong> An earlier test used 2,000 reviews and ten issue types. The current project uses twelve themes, so this result only describes the earlier test.</p><p><strong>How the AI worked.</strong> The AI compared each review with examples of common problems. It gave one main label when it was confident. If the review was too general, it stayed unassigned. A separate rule also flagged unexpected final charges.</p>
  <p><strong>Second check.</strong> Another AI reviewed 12 reviews without seeing the first AI label. The sample included both stores and low, middle and high star ratings.</p>
  <p><strong>Result: 8 of 12 labels matched.</strong> Seven matches were “unassigned.” Both checks found one clear unclear-pricing example. The other four reviews may be issues the first AI missed.</p>
  <ul>
    <li><code>003d35c66b30efae</code> · Unresolved issue. The writer describes following up for four months about an unusable purifier.</li>
    <li><code>00f77aeac0e11bb9</code> · Poor service quality. The writer attributes damage to an AC panel and casing to the visit. Careless behaviour is also a plausible label.</li>
    <li><code>0145a3bde59e94e7</code> · Unhelpful AI support. Repeated attempts were needed to explain the request before the writer obtained assistance.</li>
    <li><code>0126f7a2e146160d</code> · Unclear pricing. A repeat user questions the amount charged and proposes an explanation based on ratings. That explanation is the author’s belief.</li>
  </ul>
  <p>This is agreement between two AI checks, not proof of AI accuracy. There was no human gold-standard answer sheet. Some pricing examples mention InstaHelp, which is included in public feedback but not used as a starting booking for the 90-day metric.</p>
  <p><strong>Next step.</strong> Ask two people to review examples from every Golden Set theme and the unassigned group separately. Track missed issues, reviews with more than one issue, and claims that the evidence cannot support.</p>
</details>
`;
