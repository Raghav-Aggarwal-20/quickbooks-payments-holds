# Good merchants caught by QuickBooks Payments holds

**From:** Raghav Aggarwal
**Data:** 74 public QuickBooks Community threads (75 coded, 1 duplicate merchant), original posts 2025-03-04 to 2026-12-01, coded by hand ([codebook](CODEBOOK.md), [rows](data/coded_threads.csv))

## Findings
<!-- Fill from outputs/query_results.txt. Each finding states a count and n. No numbers until the rows are coded and checked. -->

1. **Most merchants never learn why their money is held.** In 57 of 74 threads (77%) neither the merchant nor Intuit's reply gives a reason. Of the 17 with a stated reason, 11 are other causes (bank-detail changes, risk or policy closures, setup notices), 5 are a new account's first payment and 1 is a volume/limit mismatch ("Bank statements did not support the current volume"). No thread cites a failed fee collection.
2. **No thread reports a release, so time to release can't be measured.** Released: 0 of 74. Still held at a later follow-up: 1. Unknown: 73. Median hold length: not computable (n=0). Nine of 74 threads (12%) are account closures with funds held; two of these say they were told to wait 180 days.
3. **Notice and documents are a smaller share than the silence.** 9 of 74 merchants (12%) say they got no email or notice; 3 mention getting one. 9 of 74 were asked for documents, with no single document dominating: bank statements (2), ID (2), "verification documents" (2), a utility or phone bill (2). Payroll was mentioned as hit in 0 of 74.

![Hold complaints by trigger](outputs/triggers_chart.png)

## Proposed A/B test: show new merchants their limit and documents before the first large invoice
- **Unit:** new Payments merchants, randomized at account approval.
- **Treatment:** before the first invoice above the merchant's approved limit, show that limit and the documents a review would need, and let the merchant upload them ahead of time. Internal review thresholds stay hidden.
- **Control:** current flow.
- **Primary metrics:** hold rate on first large payments; days from hold to release.
- **Secondary:** share released without a manual document request; support contacts per held merchant; 90-day merchant retention.
- **Guardrail:** fraud and chargeback loss per merchant against control, with a non-inferiority margin set by the risk team. Fraud is too rare to be the primary metric.
- **Why:** finding 1 says the main complaint is not knowing why. The merchant's own limit and document list are already theirs to know; the internal thresholds are what fraudsters would game, so they stay hidden.

## Limits of this data
Forum posts over-represent merchants who were angry enough to post. This is a sample of friction, not a hold rate, and it can't estimate the false-positive rate. Hold length is only known where a merchant posts a follow-up, and none in this sample reported a release, so resolution time needs internal data. Most threads have a blank or one-line body, which is why "no reason given" is so large. Coded by one person; no second-coder or re-code reliability check was run, so trigger codes carry single-coder error.
