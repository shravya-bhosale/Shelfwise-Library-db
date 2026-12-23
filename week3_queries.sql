-- SHELFWISE WEEK 3: SUBQUERIES AND CTEs
-- Run one SELECT at a time.

-- 1. Members whose loan count is above the average member loan count.
SELECT m.member_id, m.name AS member_name, COUNT(l.loan_id) AS loans_taken
FROM members m LEFT JOIN loans l ON l.member_id=m.member_id
GROUP BY m.member_id,m.name
HAVING COUNT(l.loan_id) > (
  SELECT AVG(member_loan_count) FROM (
    SELECT COUNT(l2.loan_id) AS member_loan_count
    FROM members m2 LEFT JOIN loans l2 ON l2.member_id=m2.member_id
    GROUP BY m2.member_id
  )
)
ORDER BY loans_taken DESC;

-- 2. Books borrowed more often than the average book.
SELECT b.book_id,b.title,COUNT(l.loan_id) AS times_borrowed
FROM books b LEFT JOIN loans l ON l.book_id=b.book_id
GROUP BY b.book_id,b.title
HAVING COUNT(l.loan_id) > (
  SELECT AVG(book_loan_count) FROM (
    SELECT COUNT(l2.loan_id) AS book_loan_count
    FROM books b2 LEFT JOIN loans l2 ON l2.book_id=b2.book_id
    GROUP BY b2.book_id
  )
)
ORDER BY times_borrowed DESC;

-- 3. Authors with more borrowings than the average author.
SELECT a.author_id,a.author_name,COUNT(l.loan_id) AS total_borrowings
FROM authors a
JOIN books b ON b.author_id=a.author_id
LEFT JOIN loans l ON l.book_id=b.book_id
GROUP BY a.author_id,a.author_name
HAVING COUNT(l.loan_id) > (
  SELECT AVG(author_loan_count) FROM (
    SELECT COUNT(l2.loan_id) AS author_loan_count
    FROM authors a2
    LEFT JOIN books b2 ON b2.author_id=a2.author_id
    LEFT JOIN loans l2 ON l2.book_id=b2.book_id
    GROUP BY a2.author_id
  )
)
ORDER BY total_borrowings DESC;

-- 4. CTE rewrite of Query 1. CTEs make the intermediate calculation explicit.
WITH member_totals AS (
  SELECT m.member_id,m.name AS member_name,COUNT(l.loan_id) AS loans_taken
  FROM members m LEFT JOIN loans l ON l.member_id=m.member_id
  GROUP BY m.member_id,m.name
),
average_activity AS (
  SELECT AVG(loans_taken) AS avg_loans FROM member_totals
)
SELECT mt.member_id,mt.member_name,mt.loans_taken,ROUND(aa.avg_loans,2) AS average_member_loans
FROM member_totals mt CROSS JOIN average_activity aa
WHERE mt.loans_taken>aa.avg_loans
ORDER BY mt.loans_taken DESC;

-- 5. Verify transaction volume.
SELECT COUNT(*) AS total_loan_records FROM loans;
