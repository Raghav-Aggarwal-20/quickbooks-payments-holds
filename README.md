# QuickBooks Payments holds: coding public merchant complaints

I read 106 QuickBooks Community threads from 2025-2026 where a merchant said QuickBooks Payments held their money, and hand-coded the 74 that qualified (one per merchant). The goal: see which triggers show up in hold complaints, what Intuit did, and whether the threads say how long holds last. That feeds a one-page memo with three findings and one A/B test.

- **Memo:** [MEMO.md](MEMO.md)
- **Interactive dashboard:** https://raghav-aggarwal-20.github.io/quickbooks-payments-holds/ (source: [docs/index.html](docs/index.html), also works offline). Click a bar to filter, search the quotes, and open any source thread.
- **Coded rows:** [data/coded_threads.csv](data/coded_threads.csv), every code backed by an exact quote in `evidence`

## What the data shows
| | threads (of 74) |
|---|---|
| No reason stated by the merchant or Intuit | 57 |
| New account, first payment | 5 |
| Over limit or volume mismatch | 1 |
| Account closed with funds held | 9 |
| Merchant says they got no email or notice | 9 |
| Asked for documents | 9 |
| Funds reported released | 0 |
| Payroll mentioned | 0 |

Forum posts come from merchants having a bad time, so this is a sample of friction, not a hold rate. Release times have to come from Intuit's own data; no thread reports one.

## Method
1. Found candidate threads with keyword searches of the Community (`data/candidates.csv`).
2. Read each thread and kept those that are QuickBooks Payments holds, with an original post from 2025-01-01 to 2026-12-15.
3. Coded each kept thread against [CODEBOOK.md](CODEBOOK.md). Fields the thread doesn't state stay blank; amounts and dates are never estimated.
4. `build.py` checks every row against the codebook's allowed values, loads them into SQLite, runs [sql/queries.sql](sql/queries.sql), and writes the results, chart and dashboard.

## Files
- `data/candidates.csv`: threads found by search, before screening
- `data/coded_threads.csv`: one coded row per included thread
- `CODEBOOK.md`: inclusion rules, field definitions, coding conventions
- `sql/schema.sql`, `sql/queries.sql`: SQLite table and analysis queries
- `build.py`: validation, queries, chart, dashboard
- `dashboard/template.html`: dashboard source; `build.py` embeds the data and writes `docs/index.html`
- `outputs/query_results.txt`, `outputs/triggers_chart.png`: build outputs used in the memo

## Run
```bash
pip install matplotlib
python3 build.py
```
