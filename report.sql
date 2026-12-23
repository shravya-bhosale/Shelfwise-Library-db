-- SHELFWISE WEEK 4: 10 LIBRARIAN QUESTIONS
-- Run views.sql first. Execute each query separately.

-- Q1. Which months are busiest?
SELECT strftime('%Y-%m',loan_date) AS borrowing_month,COUNT(*) AS total_loans
FROM loans GROUP BY strftime('%Y-%m',loan_date)
ORDER BY total_loans DESC,borrowing_month;

-- Q2. Which members borrow the most?
SELECT member_name,total_loans,currently_borrowed,overdue_count
FROM member_activity ORDER BY total_loans DESC LIMIT 10;

-- Q3. Which members have the most overdue books?
SELECT member_name,COUNT(*) AS overdue_books,MAX(overdue_days) AS longest_overdue_days
FROM overdue_loans GROUP BY member_id,member_name
ORDER BY overdue_books DESC,longest_overdue_days DESC LIMIT 10;

-- Q4. Which genres are borrowed least?
SELECT b.genre,COUNT(l.loan_id) AS total_borrowings
FROM books b LEFT JOIN loans l ON l.book_id=b.book_id
GROUP BY b.genre ORDER BY total_borrowings,b.genre;

-- Q5. Which five books are most popular?
SELECT b.title,a.author_name,COUNT(l.loan_id) AS times_borrowed
FROM books b JOIN authors a ON a.author_id=b.author_id
LEFT JOIN loans l ON l.book_id=b.book_id
GROUP BY b.book_id,b.title,a.author_name
ORDER BY times_borrowed DESC,b.title LIMIT 5;

-- Q6. What is borrowing volume and unique borrowers by genre?
SELECT b.genre,COUNT(l.loan_id) AS total_borrowings,
       COUNT(DISTINCT l.member_id) AS unique_borrowers
FROM books b LEFT JOIN loans l ON l.book_id=b.book_id
GROUP BY b.genre ORDER BY total_borrowings DESC;

-- Q7. What is the monthly return percentage?
SELECT strftime('%Y-%m',loan_date) AS borrowing_month,COUNT(*) AS total_loans,
       SUM(CASE WHEN return_date IS NOT NULL THEN 1 ELSE 0 END) AS returned,
       ROUND(100.0*SUM(CASE WHEN return_date IS NOT NULL THEN 1 ELSE 0 END)/COUNT(*),1)
         AS return_percentage
FROM loans GROUP BY strftime('%Y-%m',loan_date) ORDER BY borrowing_month;

-- Q8. Which genres have the longest average return time?
SELECT b.genre,ROUND(AVG(julianday(l.return_date)-julianday(l.loan_date)),1)
       AS avg_days_to_return,COUNT(*) AS returned_loan_count
FROM loans l JOIN books b ON b.book_id=l.book_id
WHERE l.return_date IS NOT NULL GROUP BY b.genre
ORDER BY avg_days_to_return DESC;

-- Q9. Which books have never been borrowed?
SELECT b.title,a.author_name,b.genre
FROM books b JOIN authors a ON a.author_id=b.author_id
LEFT JOIN loans l ON l.book_id=b.book_id
WHERE l.loan_id IS NULL ORDER BY b.title;

-- Q10. How many loans are returned, on time or overdue?
SELECT
 SUM(CASE WHEN return_date IS NOT NULL THEN 1 ELSE 0 END) AS returned,
 SUM(CASE WHEN return_date IS NULL AND date(due_date)>=date('now') THEN 1 ELSE 0 END) AS currently_on_time,
 SUM(CASE WHEN return_date IS NULL AND date(due_date)<date('now') THEN 1 ELSE 0 END) AS currently_overdue
FROM loans;
