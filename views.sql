-- SHELFWISE WEEK 3: REUSABLE VIEWS
DROP VIEW IF EXISTS overdue_loans;
CREATE VIEW overdue_loans AS
SELECT l.loan_id,m.member_id,m.name AS member_name,m.email,
       b.book_id,b.title AS book_title,a.author_name,
       l.loan_date,l.due_date,
       CAST(julianday(date('now'))-julianday(l.due_date) AS INTEGER) AS overdue_days
FROM loans l
JOIN members m ON m.member_id=l.member_id
JOIN books b ON b.book_id=l.book_id
JOIN authors a ON a.author_id=b.author_id
WHERE l.return_date IS NULL AND date(l.due_date)<date('now');

DROP VIEW IF EXISTS member_activity;
CREATE VIEW member_activity AS
SELECT m.member_id,m.name AS member_name,m.email,
       COUNT(l.loan_id) AS total_loans,
       SUM(CASE WHEN l.return_date IS NULL THEN 1 ELSE 0 END) AS currently_borrowed,
       SUM(CASE WHEN l.return_date IS NOT NULL THEN 1 ELSE 0 END) AS returned_books,
       SUM(CASE WHEN l.return_date IS NULL AND date(l.due_date)<date('now')
                THEN 1 ELSE 0 END) AS overdue_count
FROM members m LEFT JOIN loans l ON l.member_id=m.member_id
GROUP BY m.member_id,m.name,m.email;

-- Test:
SELECT * FROM overdue_loans ORDER BY overdue_days DESC;
SELECT * FROM member_activity ORDER BY total_loans DESC;
