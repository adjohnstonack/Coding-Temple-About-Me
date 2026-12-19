Library Management System
Module 3: Databases and SQL
Project Overview
The Library Management System is a Python command-line application that manages books, authors, library members, and borrowing records.

The application uses SQLite for persistent data storage and SQLAlchemy 2.0 for database operations.

Users can add books, register members, search for books, check out books, return books, and view borrowing information.

The system also includes validation and database-integrity protections to prevent invalid operations.

Technologies Used
Python 3
SQLite
SQLAlchemy 2.0
SQLAlchemy ORM
Visual Studio Code
JSON for sample data
Project Features
Book Management
Add new books
Store book titles and ISBNs
Track publication years
Track available copies
Search books by title
Find books by author
Member Management
Register library members
Store member names and email addresses
Track membership dates
Update member email addresses
Borrowing Management
Check out books to members
Record checkout dates
Record return dates
Track active borrowings
View overdue books
Update available copies automatically
Database Protection
The application includes safeguards that:

Prevent checkout when no copies are available
Prevent returning the same borrowing twice
Prevent deleting books with borrowing history
Prevent deleting members with borrowing history
Prevent duplicate ISBNs
Prevent duplicate member emails
Validate user input
Database Design
The database contains five tables:

authors
books
members
borrowings
book_authors
Authors Table
Stores information about book authors.

Fields:

id: Primary key
name: Author's name
bio: Optional biography
Books Table
Stores information about library books.

Fields:

id: Primary key
title: Book title
isbn: Unique ISBN
year_published: Publication year
available_copies: Number of copies available
Members Table
Stores information about library members.

Fields:

id: Primary key
name: Member's name
email: Unique email address
membership_date: Registration date
Borrowings Table
Tracks books borrowed by library members.

Fields:

id: Primary key
book_id: Foreign key referencing books
member_id: Foreign key referencing members
checkout_date: Date borrowed
return_date: Date returned
A NULL return_date indicates that a book has not been returned.

Book_Authors Table
Connects books and authors through a many-to-many relationship.

Fields:

book_id: Foreign key referencing books
author_id: Foreign key referencing authors
Both fields form a composite primary key.

Entity Relationship Diagram (ERD)
erDiagram
    AUTHORS ||--o{ BOOK_AUTHORS : writes
    BOOKS ||--o{ BOOK_AUTHORS : has
    BOOKS ||--o{ BORROWINGS : borrowed
    MEMBERS ||--o{ BORROWINGS : makes

    AUTHORS {
        int id PK
        string name
        string bio
    }

    BOOKS {
        int id PK
        string title
        string isbn UK
        int year_published
        int available_copies
    }

    MEMBERS {
        int id PK
        string name
        string email UK
        date membership_date
    }

    BOOK_AUTHORS {
        int book_id PK, FK
        int author_id PK, FK
    }

    BORROWINGS {
        int id PK
        int book_id FK
        int member_id FK
        date checkout_date
        date return_date
    }
Database Relationships
Books and Authors
Books and authors have a many-to-many relationship.

A book can have multiple authors, and an author can write multiple books.

The book_authors association table manages this relationship.

Books and Borrowings
A book can have multiple borrowing records.

Each borrowing record references one book.

This creates a one-to-many relationship.

Members and Borrowings
A member can have multiple borrowing records.

Each borrowing record references one member.

This creates another one-to-many relationship.

Project Files
models.py
Defines the SQLAlchemy models, database relationships, engine, and database initialization.

crud.py
Contains functions for creating, reading, updating, and deleting database records.

main.py
Provides the command-line interface and menu options.

seed.py
Loads sample information from sample_data.json into the database.

sample_data.json
Contains sample authors, books, members, and borrowing records.

requirements.txt
Lists the required Python dependencies.

library.db
SQLite database containing application data.

test_models.py
Used to test database initialization.

test_crud.py
Used to test CRUD operations and data integrity.

test_main.py
Used to test command-line handlers.

Installation Instructions
1. Download the Project
Download or clone the project files to your computer.

2. Open the Project
Open the project folder in Visual Studio Code.

3. Install Dependencies
Open the terminal and run:

pip install -r requirements.txt
The project uses:

SQLAlchemy==2.0.36
4. Initialize the Database
Run:

python test_models.py
This creates the database tables if they do not already exist.

5. Load Sample Data
Run:

python seed.py
The sample data includes:

3 authors
5 books
4 members
6 borrowing records
Some borrowings are returned, while others remain active.

6. Start the Application
Run:

python main.py
Command-Line Menu
When the application starts, the following menu appears:

Library Management System

1. Add a book
2. Add a member
3. Search books
4. Check out a book
5. Return a book
6. View member's borrowings
7. View overdue books
8. Exit
Users select an option by entering the corresponding number.

Example Application Workflow
Add a Book
Select option 1.

Enter:

Book title
ISBN
Publication year
Number of available copies
The application saves the new book.

Register a Member
Select option 2.

Enter:

Member name
Email address
The application registers the member.

Search for Books
Select option 3.

Enter a keyword from a book title.

The application displays matching books.

Check Out a Book
Select option 4.

Enter:

Book ID
Member ID
The system creates a borrowing record and decreases the available-copy count.

Return a Book
Select option 5.

Enter the borrowing ID.

The system records the return date and increases the available-copy count.

View Active Borrowings
Select option 6.

Enter a member ID.

The application displays that member's active borrowings.

View Overdue Books
Select option 7.

The system displays books checked out more than 14 days ago that have not been returned.

Exit
Select option 8.

The application closes.

Testing
The project was developed and tested incrementally.

Database Tests
Database initialization
Table creation
Record insertion
Relationship navigation
Database record counts
CRUD Tests
Add authors
Add books
Add members
Check out books
Search for books
Update member information
Return books
Prevent invalid deletions
Reliability Tests
The following protections were verified:

Checkout is rejected when no copies are available.
An already returned borrowing cannot be returned again.
Books with active borrowings cannot be deleted.
Members with active borrowings cannot be deleted.
Historical borrowing records are protected from deletion.
Command-Line Testing
The application was also tested for:

Invalid menu selections
Invalid book ID input
Returning to the menu after an error
Exiting the application normally
Important Design Decisions
Separate Borrowing Model
A separate Borrowing model was created to track the relationship between books and members.

This model stores checkout and return dates.

It also allows the application to maintain borrowing history and identify overdue books.

Protecting Borrowing History
The application prevents deletion of books or members when borrowing history exists.

This is stricter than the minimum requirement of blocking active borrowings.

The decision protects historical borrowing information from accidental deletion.

Using SQLAlchemy ORM
SQLAlchemy ORM was used instead of raw SQL statements.

This allows database operations to be performed using Python classes and objects.

The implementation uses SQLAlchemy 2.0 features, including:

Mapped
mapped_column
relationship
Session
ForeignKey
Challenges and Lessons Learned
One challenge was understanding relationships between books, authors, members, and borrowing records.

The many-to-many relationship between books and authors required an association table.

Another challenge involved accessing related objects after database sessions had closed.

This was addressed using eager loading with joinedload().

The project also required careful testing to ensure available-copy counts remained accurate during checkouts and returns.

These challenges reinforced the importance of database design, testing, and data integrity.

Future Improvements
Possible improvements include:

Adding book genres
Adding a graphical user interface
Creating borrowing-history reports
Supporting multiple library branches
Adding advanced search options
Exporting borrowing reports to CSV
Adding automated unit tests
Conclusion
The Library Management System demonstrates the use of Python, SQLite, and SQLAlchemy to build a database-backed command-line application.

The project combines database design, relationships, CRUD operations, input validation, and persistent data storage.

It provides a foundation for expanding into a more advanced library management application.