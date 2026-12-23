# 📚 ShelfWise – Library Management Database

**Week 1 Internship Project | SQL & Database Management**

## 📌 Project Overview

ShelfWise is a beginner-friendly Library Management Database developed using SQLite. The project focuses on designing and managing a relational database to store book information, library member details, and borrowing transactions.

The database allows users to organize library records efficiently and retrieve meaningful information using SQL queries.

## 🎯 Project Objectives

- Design a relational database with three interconnected tables.
- Understand database creation, tables, rows, columns, and data types.
- Implement Primary Keys and Foreign Keys.
- Insert and manage realistic sample records.
- Retrieve information using SQL queries.
- Apply filtering, sorting, and pattern matching techniques.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| SQLite | Database management |
| DB Browser for SQLite | Database creation and query execution |
| Visual Studio Code | Writing and managing SQL files |
| SQL | Database operations and data retrieval |
| Git & GitHub | Version control and project hosting |

## 🗂️ Project Structure

```text
ShelfWise/
│
├── shelfwise.db
│
├── schema.sql
│
├── seed.sql
│
├── queries_week1.sql
│
└── README.md
```

## 🏗️ Database Design

The project consists of three relational tables.

### 1. Books Table

Stores information about books available in the library.

| Column | Description |
|---|---|
| book_id | Unique book identifier (Primary Key) |
| title | Name of the book |
| author | Book author's name |
| genre | Book category |
| publication_year | Year of publication |
| isbn | Unique book identification number |

### 2. Members Table

Stores information about registered library members.

| Column | Description |
|---|---|
| member_id | Unique member identifier (Primary Key) |
| name | Member's full name |
| email | Member's email address |
| join_date | Membership registration date |

### 3. Loans Table

Maintains records of books borrowed by members.

| Column | Description |
|---|---|
| loan_id | Unique loan transaction identifier (Primary Key) |
| book_id | Reference to the Books table (Foreign Key) |
| member_id | Reference to the Members table (Foreign Key) |
| loan_date | Date the book was borrowed |
| due_date | Expected return date |
| return_date | Actual return date; NULL if not returned |

## 🔗 Database Relationships

- One book can have multiple loan records over time.
- One member can borrow multiple books.
- The Loans table connects Books and Members through Foreign Keys.

## 📊 Sample Dataset

The database contains the following sample records:

| Table | Number of Records |
|---|---:|
| Books | 20 |
| Members | 10 |
| Loans | 25 |
| **Total** | **55** |

## 💻 SQL Concepts Implemented

The following SQL commands and concepts were implemented:

- `CREATE TABLE` – Creating database tables.
- `INSERT INTO` – Inserting sample records.
- `SELECT` – Retrieving database information.
- `WHERE` – Filtering records based on conditions.
- `ORDER BY` – Sorting records.
- `LIMIT` – Restricting the number of returned records.
- `LIKE` – Searching for matching text patterns.
- `COUNT()` – Counting records.
- `PRIMARY KEY` – Ensuring unique record identification.
- `FOREIGN KEY` – Establishing relationships between tables.
- `NOT NULL` and `UNIQUE` – Applying data integrity constraints.

## 🔍 SQL Queries and Business Questions

Eight SQL queries were developed to answer practical library management questions:

1. Display all books available in the library.
2. Find books belonging to the Finance genre.
3. Display books sorted by publication year.
4. Identify the five latest published books.
5. Find books whose titles contain the word "The".
6. Find members who joined after March 1, 2026.
7. Identify books that have not yet been returned.
8. Display the five most recent loan transactions.

Additional analysis was performed to identify overdue books using date conditions and NULL values.

## ⚙️ How to Run the Project

1. Download or clone the repository.
2. Install DB Browser for SQLite.
3. Open DB Browser and create a new SQLite database named `shelfwise.db`.
4. Open and execute `schema.sql` to create the database tables.
5. Execute `seed.sql` to insert the sample records.
6. Open `queries_week1.sql` and execute the queries individually.
7. Use the Browse Data tab to inspect the inserted records and verify the database contents.

**Note:** Execute the schema on an empty database because it contains DROP TABLE statements. Run the seed file only once per newly created database.

## ✅ Project Outcomes

Through this project, I gained practical experience in:

- Designing relational database structures.
- Creating tables with appropriate data types and constraints.
- Establishing relationships between database tables.
- Inserting and validating sample data.
- Writing SQL queries to retrieve and analyze information.
- Understanding how databases support real-world library management operations.

## 🚀 Future Improvements

Potential enhancements for future development include:

- Adding a separate Genres table.
- Implementing advanced SQL JOIN operations.
- Generating reports on popular books and active members.
- Identifying overdue transactions automatically.
- Developing a user-friendly library management interface.

## 👩‍💻 Author

**Shravya Bhosale**

Information Technology Student | Aspiring Data Analyst

**Project:** ShelfWise – Library Management Database

**Skills Applied:** SQL | SQLite | Database Design | Data Management

---
