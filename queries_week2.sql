-- =====================================================
-- SHELFWISE: WEEK 2 SQL QUERIES
-- JOINs, GROUP BY, HAVING & AGGREGATE FUNCTIONS
-- =====================================================


-- 1. Find authors with more than 3 books

SELECT
    authors.author_name,
    COUNT(books.book_id) AS total_books
FROM authors
LEFT JOIN books
    ON authors.author_id = books.author_id
GROUP BY authors.author_id, authors.author_name
HAVING COUNT(books.book_id) > 3;


-- 2. Display book details with author names

SELECT
    books.book_id,
    books.title,
    authors.author_name,
    books.genre,
    books.publication_year
FROM books
INNER JOIN authors
    ON books.author_id = authors.author_id
ORDER BY books.title ASC;


-- 3. Display borrowing details with member and book information

SELECT
    loans.loan_id,
    members.name AS member_name,
    books.title AS book_title,
    loans.loan_date,
    loans.due_date,
    loans.return_date
FROM loans
INNER JOIN members
    ON loans.member_id = members.member_id
INNER JOIN books
    ON loans.book_id = books.book_id
ORDER BY loans.loan_date DESC;


-- 4. Display member borrowing history with author details

SELECT
    members.name AS member_name,
    members.email,
    books.title AS book_title,
    authors.author_name,
    loans.loan_date,
    loans.due_date
FROM loans
INNER JOIN members
    ON loans.member_id = members.member_id
INNER JOIN books
    ON loans.book_id = books.book_id
INNER JOIN authors
    ON books.author_id = authors.author_id
ORDER BY members.name ASC;


-- 5. Display currently borrowed books

SELECT
    members.name AS member_name,
    books.title AS book_title,
    authors.author_name,
    loans.loan_date,
    loans.due_date
FROM loans
INNER JOIN members
    ON loans.member_id = members.member_id
INNER JOIN books
    ON loans.book_id = books.book_id
INNER JOIN authors
    ON books.author_id = authors.author_id
WHERE loans.return_date IS NULL
ORDER BY loans.due_date ASC;


-- 6. Find books that have never been borrowed

SELECT
    books.book_id,
    books.title,
    authors.author_name,
    books.genre
FROM books
INNER JOIN authors
    ON books.author_id = authors.author_id
LEFT JOIN loans
    ON books.book_id = loans.book_id
WHERE loans.loan_id IS NULL
ORDER BY books.title ASC;


-- 7. Count total books written by each author

SELECT
    authors.author_name,
    COUNT(books.book_id) AS total_books
FROM authors
LEFT JOIN books
    ON authors.author_id = books.author_id
GROUP BY authors.author_id, authors.author_name
ORDER BY total_books DESC;


-- 8. Count total books borrowed by each member

SELECT
    members.name AS member_name,
    COUNT(loans.loan_id) AS total_borrowed
FROM members
LEFT JOIN loans
    ON members.member_id = loans.member_id
GROUP BY members.member_id, members.name
ORDER BY total_borrowed DESC;


-- 9. Count books available in each genre

SELECT
    genre,
    COUNT(book_id) AS total_books
FROM books
GROUP BY genre
ORDER BY total_books DESC;


-- 10. Calculate overdue days for unreturned books

SELECT
    members.name AS member_name,
    books.title AS book_title,
    loans.due_date,
    CAST(
        julianday(date('now')) -
        julianday(loans.due_date)
        AS INTEGER
    ) AS overdue_days
FROM loans
INNER JOIN members
    ON loans.member_id = members.member_id
INNER JOIN books
    ON loans.book_id = books.book_id
WHERE loans.return_date IS NULL
AND date(loans.due_date) < date('now')
ORDER BY overdue_days DESC;


-- 11. Calculate total borrowing statistics

SELECT
    COUNT(*) AS total_loans,
    SUM(
        CASE
            WHEN return_date IS NULL THEN 1
            ELSE 0
        END
    ) AS currently_borrowed,
    SUM(
        CASE
            WHEN return_date IS NOT NULL THEN 1
            ELSE 0
        END
    ) AS returned_books
FROM loans;


-- 12. Calculate book return percentage

SELECT
    COUNT(*) AS total_loans,
    SUM(
        CASE
            WHEN return_date IS NOT NULL THEN 1
            ELSE 0
        END
    ) AS returned_books,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN return_date IS NOT NULL THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS return_percentage
FROM loans;


-- 13. Validate foreign key constraints

PRAGMA foreign_keys = ON;

PRAGMA foreign_key_check;


