from sqlalchemy import create_engine, String, Integer, ForeignKey, Table, Column, Date
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import date

engine = create_engine("sqlite:///library.db", echo=False)


class Base(DeclarativeBase):
    pass


book_authors = Table(
    "book_authors",
    Base.metadata,
    Column("book_id", Integer, ForeignKey("books.id"), primary_key=True),
    Column("author_id", Integer, ForeignKey("authors.id"), primary_key=True)
)


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    bio: Mapped[str | None] = mapped_column(String(500), nullable=True)

    books: Mapped[list["Book"]] = relationship(
        secondary=book_authors,
        back_populates="authors"
    )


class Member(Base):
    __tablename__ = "members"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    membership_date: Mapped[date] = mapped_column(Date)

    borrowings: Mapped[list["Borrowing"]] = relationship(
        back_populates="member"
    )


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    isbn: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    year_published: Mapped[int | None] = mapped_column(nullable=True)
    available_copies: Mapped[int] = mapped_column(default=1)

    authors: Mapped[list["Author"]] = relationship(
        secondary=book_authors,
        back_populates="books"
    )

    borrowings: Mapped[list["Borrowing"]] = relationship(
        back_populates="book"
    )


class Borrowing(Base):
    __tablename__ = "borrowings"

    id: Mapped[int] = mapped_column(primary_key=True)

    book_id: Mapped[int] = mapped_column(
        ForeignKey("books.id")
    )

    member_id: Mapped[int] = mapped_column(
        ForeignKey("members.id")
    )

    checkout_date: Mapped[date] = mapped_column(Date)

    return_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    book: Mapped["Book"] = relationship(
        back_populates="borrowings"
    )

    member: Mapped["Member"] = relationship(
        back_populates="borrowings"
    )


def init_db():
    Base.metadata.create_all(engine)