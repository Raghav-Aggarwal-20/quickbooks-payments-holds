# QuickBooks Payments holds: coding public merchant complaints

Hand-coded sample of public QuickBooks Community threads where QuickBooks Payments held a merchant's funds. Used to size which triggers drive hold complaints and how long holds last, and to propose one A/B test.

## Files
- `data/candidates.csv`: threads found by search, before screening
- `data/coded_threads.csv`: one coded row per included thread
- `CODEBOOK.md`: inclusion rules and field definitions
- `sql/schema.sql`, `sql/queries.sql`: SQLite table and analysis queries
- `build.py`: loads the CSV, runs the queries, writes `outputs/query_results.txt` and `outputs/triggers_chart.png`
- `MEMO.md`: one-page memo

## Run
```bash
pip install matplotlib
python3 build.py
```

## Caveat
Forum posts over-represent angry merchants. This measures friction, not the hold rate.
