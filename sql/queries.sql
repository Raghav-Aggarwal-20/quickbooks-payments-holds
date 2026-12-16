-- q1: threads and share by trigger
WITH base AS (SELECT * FROM threads WHERE dup_of IS NULL OR dup_of = '')
SELECT trigger, COUNT(*) AS n,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM base), 1) AS pct
FROM base GROUP BY trigger ORDER BY n DESC;

-- q2: trigger x action
WITH base AS (SELECT * FROM threads WHERE dup_of IS NULL OR dup_of = '')
SELECT trigger, action, COUNT(*) AS n FROM base GROUP BY trigger, action ORDER BY trigger, n DESC;

-- q3: resolution status and reported hold length by trigger (median computed in build.py)
WITH base AS (SELECT * FROM threads WHERE dup_of IS NULL OR dup_of = '')
SELECT trigger,
       SUM(resolved = 'yes') AS released, SUM(resolved = 'no') AS still_held, SUM(resolved = 'unknown') AS unknown,
       SUM(hold_days IS NOT NULL) AS n_with_days
FROM base GROUP BY trigger ORDER BY released DESC;

-- q4: payroll hit, no notice, dollar amounts stated
WITH base AS (SELECT * FROM threads WHERE dup_of IS NULL OR dup_of = '')
SELECT COUNT(*) AS threads,
       SUM(payroll_hit) AS payroll_hit,
       SUM(notified = 0) AS no_notice,
       SUM(doc_request) AS doc_requests,
       SUM(amount_usd IS NOT NULL) AS n_with_amount,
       SUM(amount_usd) AS total_usd_stated
FROM base;

-- q6: how much text the evidence rests on
WITH base AS (SELECT * FROM threads WHERE dup_of IS NULL OR dup_of = '')
SELECT COUNT(*) AS threads,
       SUM(evidence LIKE 'title:%' AND instr(evidence, '"; ') = 0) AS title_only,
       SUM(evidence LIKE '%title:%') AS quotes_title,
       SUM(doc_request = 1) AS doc_request_flag,
       SUM(action = 'doc_request') AS doc_request_as_top_action
FROM base;
