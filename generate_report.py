"""Create REPORT_RESULTS.md with live query outputs from shelfwise.db."""
import sqlite3
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DB=ROOT/"shelfwise.db"
OUT=ROOT/"REPORT_RESULTS.md"
QUERIES=[
("Q1. Busiest borrowing months","""SELECT strftime('%Y-%m',loan_date) month,COUNT(*) loans FROM loans GROUP BY month ORDER BY loans DESC,month"""),
("Q2. Most active members","""SELECT member_name,total_loans,currently_borrowed,overdue_count FROM member_activity ORDER BY total_loans DESC LIMIT 10"""),
("Q3. Members with most overdue books","""SELECT member_name,COUNT(*) overdue_books,MAX(overdue_days) longest_overdue_days FROM overdue_loans GROUP BY member_id,member_name ORDER BY overdue_books DESC,longest_overdue_days DESC LIMIT 10"""),
("Q4. Least-borrowed genres","""SELECT b.genre,COUNT(l.loan_id) total_borrowings FROM books b LEFT JOIN loans l ON l.book_id=b.book_id GROUP BY b.genre ORDER BY total_borrowings,b.genre"""),
("Q5. Most popular books","""SELECT b.title,a.author_name,COUNT(l.loan_id) times_borrowed FROM books b JOIN authors a ON a.author_id=b.author_id LEFT JOIN loans l ON l.book_id=b.book_id GROUP BY b.book_id,b.title,a.author_name ORDER BY times_borrowed DESC,b.title LIMIT 5"""),
("Q6. Borrowing volume by genre","""SELECT b.genre,COUNT(l.loan_id) total_borrowings,COUNT(DISTINCT l.member_id) unique_borrowers FROM books b LEFT JOIN loans l ON l.book_id=b.book_id GROUP BY b.genre ORDER BY total_borrowings DESC"""),
("Q7. Monthly return percentage","""SELECT strftime('%Y-%m',loan_date) month,COUNT(*) total_loans,SUM(CASE WHEN return_date IS NOT NULL THEN 1 ELSE 0 END) returned,ROUND(100.0*SUM(CASE WHEN return_date IS NOT NULL THEN 1 ELSE 0 END)/COUNT(*),1) return_percentage FROM loans GROUP BY month ORDER BY month"""),
("Q8. Average return time by genre","""SELECT b.genre,ROUND(AVG(julianday(l.return_date)-julianday(l.loan_date)),1) avg_days_to_return,COUNT(*) returned_loan_count FROM loans l JOIN books b ON b.book_id=l.book_id WHERE l.return_date IS NOT NULL GROUP BY b.genre ORDER BY avg_days_to_return DESC"""),
("Q9. Books never borrowed","""SELECT b.title,a.author_name,b.genre FROM books b JOIN authors a ON a.author_id=b.author_id LEFT JOIN loans l ON l.book_id=b.book_id WHERE l.loan_id IS NULL ORDER BY b.title"""),
("Q10. Loan status summary","""SELECT SUM(CASE WHEN return_date IS NOT NULL THEN 1 ELSE 0 END) returned,SUM(CASE WHEN return_date IS NULL AND date(due_date)>=date('now') THEN 1 ELSE 0 END) currently_on_time,SUM(CASE WHEN return_date IS NULL AND date(due_date)<date('now') THEN 1 ELSE 0 END) currently_overdue FROM loans""")
]
def table(headers,rows):
    if not rows: return "_No rows returned._"
    out=["| "+" | ".join(headers)+" |","| "+" | ".join(["---"]*len(headers))+" |"]
    for row in rows:
        out.append("| "+" | ".join("—" if x is None else str(x).replace("|","\\|") for x in row)+" |")
    return "\n".join(out)
def main():
    if not DB.exists(): raise FileNotFoundError("shelfwise.db not found.")
    with sqlite3.connect(DB) as con:
        views={r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='view'")}
        if not {"overdue_loans","member_activity"}.issubset(views):
            raise RuntimeError("Run views.sql first.")
        chunks=["# ShelfWise – Generated Week 4 Results","",
                f"Loan records: **{con.execute('SELECT COUNT(*) FROM loans').fetchone()[0]}**",""]
        for title,sql in QUERIES:
            cur=con.execute(sql); rows=cur.fetchall()
            chunks += [f"## {title}","",table([d[0] for d in cur.description],rows),""]
    OUT.write_text("\n".join(chunks),encoding="utf-8")
    print("Created REPORT_RESULTS.md")
if __name__=="__main__": main()
