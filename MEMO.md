# QuickBooks Payments holds: what 74 merchant complaints show

**From:** Raghav Aggarwal
**Data:** 74 QuickBooks Community threads first posted 2025-03-04 to 2026-12-01, one per merchant, coded by hand ([codebook](CODEBOOK.md), [rows](data/coded_threads.csv), [queries](sql/queries.sql), [interactive dashboard](https://raghav-aggarwal-20.github.io/quickbooks-payments-holds/))

**Bottom line:** Merchants who post about a hold usually can't say why it happened, and most say nothing about how it ended. Forum posts can show what a hold feels like to the merchant. They can't size the triggers or time the release, so the test below is built to get those numbers from Intuit's own data.

## Findings

1. **Most posts don't say why the money is held.** In 57 of 74 threads (77%), neither the merchant nor Intuit's reply gives a specific reason. Some of that is thin data: in 30 threads the post title is the only evidence. Of the 17 threads that give a reason, 5 are a new account's first payment, 1 is a volume check ("Bank statements did not support the current volume", $136K held) and 11 are other causes, such as a changed bank account, a setup notice or a policy closure. No thread blames a failed fee collection. 9 of 74 merchants say they got no email explaining the hold.

2. **Closures carry the most risk to the merchant.** 9 of 74 threads (12%) are accounts that were closed with funds still held, and two merchants say Intuit told them to wait 180 days. Nine threads state an amount, from $152 to $166,000, and five of the nine are $28,000 or more.

3. **Release time and payroll impact don't show up in public posts.** No thread says the funds were released. One merchant posted again to say the money was still held. So the median time to release is unknown (n=0). No merchant mentions payroll (0 of 74).

![Hold complaints by trigger](outputs/triggers_chart.png)

## Proposed A/B test: show new merchants their limit and document list before the first large invoice

- **Unit:** new Payments merchants, randomized at account approval.
- **Treatment:** when a merchant creates an invoice above their approved processing limit, show them that limit and the documents a review would ask for, and let them upload those before the customer pays. Internal review thresholds stay hidden.
- **Control:** the current flow.
- **Primary metrics:** hold rate on the first invoice above the limit; days from hold to release.
- **Secondary:** share of reviews closed without a manual document request; support contacts per held merchant; 90-day retention.
- **Guardrail:** fraud and chargeback loss per merchant, with a non-inferiority margin set by the risk team. Fraud is too rare to be the primary metric.

New accounts and volume checks are the triggers a merchant could see coming, and they account for 5 of the 9 document requests in the sample (bank statements, ID, a utility or phone bill, company documents). Showing the merchant their own limit gives nothing away to fraudsters. Showing the internal thresholds would, so they stay hidden.

## Limits

Merchants who post on a forum are the ones having a bad time, so this is a sample of friction, not a hold rate, and it can't estimate how many holds were false positives. Threads came from keyword searches of the Community, so the mix of triggers depends on the search terms. One person coded every thread, and no second-coder check was run.
