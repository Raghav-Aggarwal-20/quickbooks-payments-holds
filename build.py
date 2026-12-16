"""Load coded threads into SQLite, run sql/queries.sql, and draw the trigger chart.

Usage: python3 build.py [path/to/coded_threads.csv] [output_dir]
"""
import csv, json, sqlite3, statistics, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/coded_threads.csv"
out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "outputs"
out.mkdir(parents=True, exist_ok=True)

NUM = {"doc_request", "payroll_hit", "notified", "amount_usd", "hold_days"}
db = sqlite3.connect(out / "threads.db")
db.execute("DROP TABLE IF EXISTS threads")
db.executescript((ROOT / "sql/schema.sql").read_text())
cols = [r[1] for r in db.execute("PRAGMA table_info(threads)")]
with open(src, newline="") as f:
    rows = [[(float(r[c]) if c in NUM and r.get(c, "").strip() else (r.get(c, "").strip() or None)) for c in cols]
            for r in csv.DictReader(f)]
# check codes against CODEBOOK.md before anything is counted
ALLOWED = {"trigger": {"new_account_first_large", "limit_exceeded", "fee_collection_failure", "other", "unknown"},
           "action": {"hold", "doc_request", "closure", "reserve"}, "resolved": {"yes", "no", "unknown"}}
for r in rows:
    rec = dict(zip(cols, r))
    bad = [c for c, ok in ALLOWED.items() if rec[c] not in ok]
    assert not bad, f"thread {rec['thread_id']}: bad {bad}"
    assert rec["evidence"], f"thread {rec['thread_id']}: no evidence"
    assert rec["doc_request"] in (0, 1) and rec["payroll_hit"] in (0, 1), f"thread {rec['thread_id']}: flag not 0/1"
    assert "2025-01-01" <= rec["post_date"] <= "2026-12-15", f"thread {rec['thread_id']}: date out of range"
assert len({r[0] for r in rows}) == len(rows), "duplicate thread_id"
db.executemany(f"INSERT INTO threads VALUES ({','.join('?' * len(cols))})", rows)

report = []
for block in (ROOT / "sql/queries.sql").read_text().split("\n\n"):
    title = block.splitlines()[0]
    cur = db.execute(block)
    hdr = [d[0] for d in cur.description]
    report.append(f"{title}\n" + " | ".join(hdr) + "\n" + "\n".join(" | ".join("" if v is None else str(v) for v in r) for r in cur))

# median hold days per trigger (SQLite has no median)
days = {}
for t, d in db.execute("SELECT trigger, hold_days FROM threads WHERE (dup_of IS NULL OR dup_of='') AND hold_days IS NOT NULL"):
    days.setdefault(t, []).append(d)
report.append("-- q5: median reported hold days by trigger\ntrigger | median_days | n\n" +
              "\n".join(f"{t} | {statistics.median(v):g} | {len(v)}" for t, v in sorted(days.items())))
(out / "query_results.txt").write_text("\n\n".join(report) + "\n")
print("\n\n".join(report))

# chart: thread count by trigger, labelled with median days and n
counts = db.execute("SELECT trigger, COUNT(*) FROM threads WHERE dup_of IS NULL OR dup_of='' GROUP BY trigger ORDER BY COUNT(*)").fetchall()
labels = {"new_account_first_large": "New account, first large payment", "limit_exceeded": "Over limit or volume mismatch",
          "fee_collection_failure": "Fees couldn't be collected", "unknown": "No reason given", "other": "Other"}
total = sum(n for _, n in counts)
fig, ax = plt.subplots(figsize=(8, 0.6 * len(counts) + 1.6), dpi=200)
bars = ax.barh([labels.get(t, t) for t, _ in counts], [n for _, n in counts], color="#2E6DB4", height=0.6)
for (t, n), b in zip(counts, bars):
    d = days.get(t)
    note = f"{n} ({100*n/total:.0f}%)  ·  " + (f"median {statistics.median(d):g} days held, n={len(d)}" if d else "hold length not reported")
    ax.text(b.get_width() + total * 0.01, b.get_y() + b.get_height() / 2, note, va="center", fontsize=8.5, color="#333")
ax.set_xlim(0, max(n for _, n in counts) * 1.9)
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.set_xlabel("Hold complaint threads")
ax.set_title(f"QuickBooks Payments hold complaints by trigger (n={total} threads)", loc="left", fontsize=11)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.text(0.01, 0.01, "Source: public QuickBooks Community threads, coded by hand. A sample of complaints, not a hold rate.", fontsize=7, color="#666")
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(out / "triggers_chart.png")
print(f"\nwrote {out/'triggers_chart.png'}")

# interactive dashboard: one self-contained HTML file, data embedded
actions = {"hold": "Hold only", "doc_request": "Asked for documents", "reserve": "Reserve", "closure": "Account closed"}
data = {"trigger_labels": labels, "action_labels": actions,
        "rows": [dict(zip(cols, r)) for r in db.execute("SELECT * FROM threads ORDER BY post_date")]}
html = (ROOT / "dashboard/template.html").read_text().replace("/*DATA*/", json.dumps(data).replace("</", "<\\/"))
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs/index.html").write_text(html)
print(f"wrote {ROOT/'docs/index.html'}")
