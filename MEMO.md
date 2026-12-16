# QuickBooks Payments holds: what 75 merchant complaints show

**From:** Raghav Aggarwal
**Data:** 75 QuickBooks Community threads first posted 2025-03-04 to 2026-12-01, one per merchant, coded by hand ([codebook](CODEBOOK.md), [rows](data/coded_threads.csv), [queries](sql/queries.sql), [interactive dashboard](https://raghav-aggarwal-20.github.io/quickbooks-payments-holds/))

**Bottom line:** Merchants who post about a hold usually can't say why it happened, and most say nothing about how it ended. Forum posts can show what a hold feels like to the merchant. They can't size the triggers or time the release, so the test below is built to get those numbers from Intuit's own data.

## Findings

1. **Most posts don't say why the money is held.** In 57 of 75 threads (76%), neither the merchant nor Intuit's reply gives a specific reason. Some of that is thin data: in 30 threads the post title is the only evidence. Of the 18 threads that give a reason, 5 are a new account's first payment, 2 are limit or volume checks and 11 are other causes, such as a changed bank account, a setup notice or a policy closure. No thread blames a failed fee collection. 9 of 75 merchants say they got no email explaining the hold.

2. **Closures carry the most risk to the merchant.** 9 of 75 threads (12%) are accounts that were closed with funds still held, and two merchants say Intuit told them to wait 180 days. Ten threads state an amount, from $152 to $166,000, and six of the ten are $28,000 or more.

3. **The clearest case is a limit the merchant was never told about.** In one thread (Sept 2026), QuickBooks held a $50,000 payment from a three-year client, asked for bank statements and the client contract, then said the account had a "$50,000 inbound transaction limit". The merchant had "multiple emails from QuickBooks confirming that our account is approved for a $500,000 rolling 30-day limit", and the hold meant they were "unable to process payroll on time". It is the only payroll case in the sample (1 of 75). No thread says the funds were released, and one merchant posted again to say the money was still held, so the median time to release is unknown (n=0).

![Hold complaints by trigger](outputs/triggers_chart.png)

## Proposed A/B test: show merchants their limit and document list before a large invoice

- **Unit:** Payments merchants, randomized by merchant and stratified by account age (new vs. established).
- **Treatment:** when a merchant creates an invoice above their approved processing limit, show them that limit and the documents a review would ask for, and let them upload those before the customer pays. Internal review thresholds stay hidden.
- **Control:** the current flow.
- **Primary metrics:** hold rate on invoices above the limit; days from hold to release.
- **Secondary:** share of reviews closed without a manual document request; support contacts per held merchant; 90-day retention.
- **Guardrail:** fraud and chargeback loss per merchant, with a non-inferiority margin set by the risk team. Fraud is too rare to be the primary metric.

New accounts and limit checks are the triggers a merchant could see coming, and they account for 6 of the 10 document requests in the sample (bank statements, ID, a utility or phone bill, company documents, a client contract). The September 2026 thread shows the precondition: the limit shown to the merchant has to be the one the review enforces, or the treatment repeats the $50,000 vs. $500,000 problem. Showing the merchant their own limit gives nothing away to fraudsters. Showing the internal thresholds would, so they stay hidden.

## Limits

Merchants who post on a forum are the ones having a bad time, so this is a sample of friction, not a hold rate, and it can't estimate how many holds were false positives. Threads came from keyword searches of the Community, so the mix of triggers depends on the search terms, and they missed at least one relevant thread (the September 2026 limit case, added after review). One person coded every thread, and no second-coder check was run.
