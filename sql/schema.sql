CREATE TABLE threads (
  thread_id TEXT PRIMARY KEY, url TEXT, post_date TEXT,
  trigger TEXT, action TEXT, doc_request INTEGER, docs_requested TEXT,
  amount_usd REAL, hold_days REAL, resolved TEXT, payroll_hit INTEGER,
  notified INTEGER, intuit_reply_reason TEXT, evidence TEXT, dup_of TEXT, coder_check TEXT
);
