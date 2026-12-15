# Good merchants caught by QuickBooks Payments holds

**From:** Raghav Aggarwal
**Data:** [N] public QuickBooks Community threads, [date range], coded by hand ([codebook](CODEBOOK.md), [rows](data/coded_threads.csv))

## Findings
<!-- Fill from outputs/query_results.txt. Each finding states a count and n. No numbers until the rows are coded and checked. -->

1. **[Top trigger]** [count] of [N] threads ([pct]%).
2. **[Resolution]** [released / still held / unknown]. Median reported hold [X] days (n=[k]).
3. **[Notice and documents]** [no_notice] of [N] merchants say they got no email. [doc_requests] were asked for documents, most often [docs].

![Hold complaints by trigger](outputs/triggers_chart.png)

## Proposed A/B test: tell new merchants the documents before the first large payment
- **Unit:** new Payments merchants, randomized at account approval.
- **Treatment:** before the first payment over the account's review threshold, show the documents a review will need and let the merchant upload them ahead of time. Do not show the threshold amount.
- **Control:** current flow.
- **Primary metric:** days from hold to release on the first large payment.
- **Secondary:** share of first large payments released without a manual document request; support contacts per held merchant; 90-day merchant retention.
- **Guardrail:** fraud and chargeback loss per merchant, with a non-inferiority margin set by the risk team. Fraud is too rare to be the primary metric.
- **Risk:** publishing review triggers helps fraudsters stay under them. Showing documents without the trigger amount limits that.

## Limits of this data
Forum posts over-represent merchants who were angry enough to post. This is a sample of friction, not a hold rate, and it can't estimate the false-positive rate. Hold length is only known where the merchant posted a follow-up. One coder; [k] threads re-coded with [x]% agreement on trigger.
