# Codebook

One row per thread in `data/coded_threads.csv`. Code only what the thread says. Leave a field blank when the thread doesn't state it. Every non-blank field needs a supporting quote in `evidence`.

## Inclusion
- QuickBooks Payments (card or ACH from customers). Exclude Payroll, Bill Pay and bookkeeping-only threads.
- Original post dated 2025-01-01 to 2026-12-15.
- One row per merchant. If the same merchant posts twice, keep the thread with more detail and set `dup_of` on the other.

## Fields
| field | values | rule |
|---|---|---|
| thread_id | text | trailing number in the URL |
| url | text | |
| post_date | YYYY-MM-DD | original post |
| trigger | new_account_first_large, limit_exceeded, fee_collection_failure, other, unknown | the reason for the hold. `limit_exceeded` also covers a limit or volume mismatch. Use the merchant's or Intuit's stated reason. `unknown` when nobody says why |
| action | hold, doc_request, closure, reserve | what Intuit did. If several, take the most severe: closure > reserve > doc_request > hold |
| doc_request | 1/0 | Intuit asked for documents |
| docs_requested | text | e.g. "bank statements 6 months; invoice; contract" |
| amount_usd | number | held amount, as stated |
| hold_days | number | days from hold start to release, only when both are stated or the post states the length |
| resolved | yes, no, unknown | `yes` only if the thread says funds were released |
| payroll_hit | 1/0 | merchant says the hold affected payroll |
| notified | 1/0/blank | 0 when the merchant says they got no email or notice |
| intuit_reply_reason | text | Intuit's stated reason, if any |
| evidence | text | short exact quotes supporting the codes |
| dup_of | thread_id | |
| coder_check | text | initials after manual review |

## Coding conventions used
- Only the original poster's case is coded; other merchants replying in the thread are not.
- `resolved = no` only when the merchant posts a later follow-up saying funds are still held.
- `hold_days` is left blank for holds still running at the last post.
- `amount_usd` is coded for a stated figure ("nearly $40k" = 40000); lower bounds ("over 20K") are left blank.
- A blank-body thread whose title states a hold or review is kept, with the title quoted as evidence.
- Generic, hedged Intuit replies ("could be due to") are not coded as `intuit_reply_reason`.
- `payroll_hit` and `doc_request` are 0 unless the thread states them.

## Reliability check
Re-code 10 random threads the next day without looking at the first codes. Report agreement on `trigger` and `action`.
