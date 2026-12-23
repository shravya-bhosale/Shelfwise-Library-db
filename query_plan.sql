-- WEEK 3: QUERY PLAN COMPARISON
-- Run this first BEFORE indexes.sql; record SCAN/SEARCH.
EXPLAIN QUERY PLAN
SELECT loan_id,book_id,member_id,loan_date,due_date,return_date
FROM loans WHERE member_id=3;

-- Run the same statement again AFTER indexes.sql.
EXPLAIN QUERY PLAN
SELECT loan_id,book_id,member_id,loan_date,due_date,return_date
FROM loans WHERE member_id=3;

-- A broad query may still be better served by a scan.
EXPLAIN QUERY PLAN
SELECT * FROM loans WHERE loan_date>='2026-01-01';
