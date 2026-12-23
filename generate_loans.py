"""Add deterministic synthetic loans until the database has at least 225 records.
Run: python generate_loans.py
"""
import sqlite3, random
from datetime import date, timedelta
from pathlib import Path

DB = Path(__file__).with_name("shelfwise.db")
TARGET = 225

def main():
    if not DB.exists():
        raise FileNotFoundError("shelfwise.db not found. Copy your database here first.")
    rng = random.Random(42)
    with sqlite3.connect(DB) as con:
        con.execute("PRAGMA foreign_keys=ON")
        required = {"authors", "books", "members", "loans"}
        tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not required.issubset(tables):
            raise RuntimeError("Database is missing required ShelfWise tables.")
        books = [r[0] for r in con.execute("SELECT book_id FROM books ORDER BY book_id")]
        members = [r[0] for r in con.execute("SELECT member_id FROM members ORDER BY member_id")]
        if not books or not members:
            raise RuntimeError("Populate books and members before generating loans.")
        count = con.execute("SELECT COUNT(*) FROM loans").fetchone()[0]
        next_id = con.execute("SELECT COALESCE(MAX(loan_id),0)+1 FROM loans").fetchone()[0]
        start = date(2026, 1, 1)
        for loan_id in range(next_id, next_id + max(0, TARGET-count)):
            member_id = members[(loan_id*7 + loan_id//9) % len(members)]
            book_id = books[(loan_id*11 + loan_id//5) % len(books)]
            loan_date = start + timedelta(days=(loan_id*3 + loan_id//4) % 345)
            due_date = loan_date + timedelta(days=14)
            returned = None if loan_id % 5 == 0 else (due_date + timedelta(days=(loan_id % 11)-3)).isoformat()
            con.execute("""INSERT INTO loans
                (loan_id,book_id,member_id,loan_date,due_date,return_date)
                VALUES (?,?,?,?,?,?)""",
                (loan_id,book_id,member_id,loan_date.isoformat(),due_date.isoformat(),returned))
        con.commit()
        print("Total loan records:", con.execute("SELECT COUNT(*) FROM loans").fetchone()[0])

if __name__ == "__main__":
    main()
