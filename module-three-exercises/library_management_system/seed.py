"""
Module 3 Project: Library Management System
seed.py - Populate the database with sample data.
"""

import json
from datetime import date
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import (
    init_db,
    engine,
    Author,
    Book,
    Member,
    Borrowing
)


def seed():
    """Load sample data and populate the library database."""

    init_db()

    file_path = Path(__file__).with_name("sample_data.json")

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    with Session(engine) as session:
        with session.begin():

            # CREATE AUTHORS

            authors = {}

            for author_data in data["authors"]:

                name = author_data["name"]

                author = session.scalar(
                    select(Author).where(
                        Author.name == name
                    )
                )

                if author is None:
                    author = Author(
                        name=name,
                        bio=author_data.get("bio")
                    )

                    session.add(author)
                    session.flush()

                authors[name] = author

            # CREATE BOOKS

            books = {}

            for book_data in data["books"]:

                isbn = book_data["isbn"]

                book = session.scalar(
                    select(Book).where(
                        Book.isbn == isbn
                    )
                )

                if book is None:
                    book = Book(
                        title=book_data["title"],
                        isbn=isbn,
                        year_published=book_data.get(
                            "year_published"
                        ),
                        available_copies=book_data.get(
                            "available_copies", 1
                        )
                    )

                    session.add(book)
                    session.flush()

                # Connect authors to their books.

                for author_name in book_data["authors"]:

                    author = authors[author_name]

                    if author not in book.authors:
                        book.authors.append(author)

                books[isbn] = book

            # CREATE MEMBERS

            members = {}

            for member_data in data["members"]:

                email = member_data["email"]

                member = session.scalar(
                    select(Member).where(
                        Member.email == email
                    )
                )

                if member is None:
                    member = Member(
                        name=member_data["name"],
                        email=email,
                        membership_date=date.today()
                    )

                    session.add(member)
                    session.flush()

                members[email] = member

            # CREATE BORROWING RECORDS

            for borrowing_data in data["borrowings"]:

                isbn = borrowing_data["book_isbn"]
                email = borrowing_data["member_email"]

                book = books[isbn]
                member = members[email]

                checkout_date = date.fromisoformat(
                    borrowing_data["checkout_date"]
                )

                return_date = None

                if borrowing_data["return_date"]:
                    return_date = date.fromisoformat(
                        borrowing_data["return_date"]
                    )

                # Avoid inserting the same sample borrowing twice.

                existing_borrowing = session.scalar(
                    select(Borrowing).where(
                        Borrowing.book_id == book.id,
                        Borrowing.member_id == member.id,
                        Borrowing.checkout_date == checkout_date
                    )
                )

                if existing_borrowing is not None:
                    continue

                borrowing = Borrowing(
                    book_id=book.id,
                    member_id=member.id,
                    checkout_date=checkout_date,
                    return_date=return_date
                )

                session.add(borrowing)

                # Only active borrowings reduce available copies.

                if return_date is None:

                    if book.available_copies <= 0:
                        raise ValueError(
                            f"No available copies of {book.title}"
                        )

                    book.available_copies -= 1

    print("Seed complete!")


if __name__ == "__main__":
    seed()