-- Run query_plan.sql BEFORE this file, then run it again AFTER.
CREATE INDEX IF NOT EXISTS idx_loans_member_id ON loans(member_id);
CREATE INDEX IF NOT EXISTS idx_loans_return_due ON loans(return_date,due_date);
ANALYZE;
PRAGMA index_list('loans');
