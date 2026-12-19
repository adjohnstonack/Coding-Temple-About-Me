"""
Module 3 Project: Library Management System
crud.py - Create, Read, Update, Delete operations
"""

from datetime import date, timedelta

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, joinedload

from models import engine, Book, Author, Member, Borrowing


# ------------------------------------------
# CREATE
# ------------------------------------------

def add_author(name: str, bio: str = None):
    """Add a new author and return the Author object."""

    with Session(engine) as session:
        try:
            author = Author(
                name=name,
                bio=bio
            )

            session.add(author)
            session.commit()
            session.refresh(author)

            return author

        except SQLAlchemyError:
            session.rollback()
            raise


def add_book(
    title: str,
    isbn: str,
    year_published: int = None,
    available_copies: int = 1
):
    """Add a new book and return the Book object."""

    if available_copies < 0:
        raise ValueError("Available copies cannot be negative.")

    with Session(engine) as session:
        try:
            book = Book(
                title=title,
                isbn=isbn,
                year_published=year_published,
                available_copies=available_copies
            )

            session.add(book)
            session.commit()
            session.refresh(book)

            return book

        except SQLAlchemyError:
            session.rollback()
            raise


def add_member(name: str, email: str):
    """Register a new member with today's date."""

    with Session(engine) as session:
        try:
            member = Member(
                name=name,
                email=email,
                membership_date=date.today()
            )

            session.add(member)
            session.commit()
            session.refresh(member)

            return member

        except SQLAlchemyError:
            session.rollback()
            raise


def checkout_book(book_id: int, member_id: int):
    """
    Check out a book to a member.

    Decrease available copies by one.
    Record today's checkout date.
    """

    with Session(engine) as session:
        try:
            book = session.get(Book, book_id)

            if book is None:
                raise ValueError("Book not found.")

            if book.available_copies <= 0:
                raise ValueError("No available copies.")

            member = session.get(Member, member_id)

            if member is None:
                raise ValueError("Member not found.")

            borrowing = Borrowing(
                book_id=book_id,
                member_id=member_id,
                checkout_date=date.today(),
                return_date=None
            )

            book.available_copies -= 1

            session.add(borrowing)
            session.commit()
            session.refresh(borrowing)

            return borrowing

        except SQLAlchemyError:
            session.rollback()
            raise


# ------------------------------------------
# READ
# ------------------------------------------

def list_books():
    """Return all books in the database."""

    with Session(engine) as session:
        return session.query(Book).all()


def search_books_by_title(title: str):
    """Search books by title, ignoring capitalization."""

    with Session(engine) as session:
        return (
            session.query(Book)
            .filter(Book.title.ilike(f"%{title}%"))
            .all()
        )


def find_books_by_author(author_name: str):
    """Find books associated with an author's name."""

    with Session(engine) as session:
        authors = (
            session.query(Author)
            .filter(
                Author.name.ilike(f"%{author_name}%")
            )
            .all()
        )

        books = []
        book_ids = set()

        for author in authors:
            for book in author.books:
                if book.id not in book_ids:
                    books.append(book)
                    book_ids.add(book.id)

        return books


def list_member_borrowings(member_id: int):
    """Return all active borrowings for a member."""

    with Session(engine) as session:
        return (
            session.query(Borrowing)
            .options(
                joinedload(Borrowing.book),
                joinedload(Borrowing.member)
            )
            .filter(
                Borrowing.member_id == member_id,
                Borrowing.return_date.is_(None)
            )
            .all()
        )


def list_overdue_books(days: int = 14):
    """
    Return active borrowings older than the specified
    number of days.

    Default overdue period is 14 days.
    """

    if days < 0:
        raise ValueError("Days cannot be negative.")

    cutoff_date = date.today() - timedelta(days=days)

    with Session(engine) as session:
        return (
            session.query(Borrowing)
            .options(
                joinedload(Borrowing.book),
                joinedload(Borrowing.member)
            )
            .filter(
                Borrowing.return_date.is_(None),
                Borrowing.checkout_date < cutoff_date
            )
            .all()
        )


# ------------------------------------------
# UPDATE
# ------------------------------------------

def return_book(borrowing_id: int):
    """
    Mark a borrowing as returned.

    Set return date to today and increase
    available copies by one.
    """

    with Session(engine) as session:
        try:
            borrowing = session.get(Borrowing, borrowing_id)

            if borrowing is None:
                raise ValueError("Borrowing not found.")

            if borrowing.return_date is not None:
                raise ValueError("Book already returned.")

            borrowing.return_date = date.today()
            borrowing.book.available_copies += 1

            session.commit()
            session.refresh(borrowing)

            return borrowing

        except SQLAlchemyError:
            session.rollback()
            raise


def update_member_email(member_id: int, new_email: str):
    """Update a member's email address."""

    with Session(engine) as session:
        try:
            member = session.get(Member, member_id)

            if member is None:
                raise ValueError("Member not found.")

            member.email = new_email

            session.commit()
            session.refresh(member)

            return member

        except SQLAlchemyError:
            session.rollback()
            raise


# ------------------------------------------
# DELETE
# ------------------------------------------

def delete_book(book_id: int):
    """
    Delete a book only if it has no borrowing history.

    Protect both active and returned borrowing records.
    """

    with Session(engine) as session:
        try:
            book = session.get(Book, book_id)

            if book is None:
                raise ValueError("Book not found.")

            borrowing = (
                session.query(Borrowing)
                .filter(Borrowing.book_id == book_id)
                .first()
            )

            if borrowing is not None:
                raise ValueError(
                    "Cannot delete a book with borrowing history."
                )

            book.authors.clear()

            session.delete(book)
            session.commit()

        except SQLAlchemyError:
            session.rollback()
            raise


def delete_member(member_id: int):
    """
    Delete a member only if they have no borrowing history.

    Protect both active and returned borrowing records.
    """

    with Session(engine) as session:
        try:
            member = session.get(Member, member_id)

            if member is None:
                raise ValueError("Member not found.")

            borrowing = (
                session.query(Borrowing)
                .filter(Borrowing.member_id == member_id)
                .first()
            )

            if borrowing is not None:
                raise ValueError(
                    "Cannot delete a member with borrowing history."
                )

            session.delete(member)
            session.commit()

        except SQLAlchemyError:
            session.rollback()
            raise