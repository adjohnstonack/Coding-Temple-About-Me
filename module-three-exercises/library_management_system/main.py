"""
Module 3 Project: Library Management System
main.py - Command-line interface
"""

from models import init_db

from crud import (
    add_book,
    add_member,
    search_books_by_title,
    checkout_book,
    return_book,
    list_member_borrowings,
    list_overdue_books,
    list_books
)

from sqlalchemy.exc import SQLAlchemyError, IntegrityError


def get_positive_number(prompt):
    """Ask for a positive whole number."""

    value = input(prompt).strip()

    if not value.isdigit() or int(value) <= 0:
        raise ValueError("Please enter a positive whole number.")

    return int(value)


def get_required_text(prompt):
    """Ask for text that cannot be empty."""

    value = input(prompt).strip()

    if not value:
        raise ValueError("This field cannot be empty.")

    return value


def handle_add_book():
    """Prompt for book details and add a new book."""

    title = get_required_text("Title: ")
    isbn = get_required_text("ISBN: ")

    year = input("Year Published (optional): ").strip()

    if year:
        year_published = get_year(year)
    else:
        year_published = None

    copies = input("Available Copies (default 1): ").strip()

    if copies:
        if not copies.isdigit():
            raise ValueError(
                "Available copies must be a non-negative whole number."
            )

        available_copies = int(copies)

    else:
        available_copies = 1

    book = add_book(
        title,
        isbn,
        year_published,
        available_copies
    )

    print(f"Added book: {book.title}")


def get_year(value):
    """Validate a publication year."""

    try:
        year = int(value)

    except ValueError:
        raise ValueError(
            "Publication year must be a whole number."
        )

    if year <= 0:
        raise ValueError(
            "Publication year must be greater than zero."
        )

    return year


def handle_add_member():
    """Prompt for member details and register a member."""

    name = get_required_text("Member Name: ")
    email = get_required_text("Email: ")

    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Please enter a valid email address.")

    member = add_member(name, email)

    print(f"Added member: {member.name}")
    print(f"Member ID: {member.id}")

def handle_search_books():
    """Search books by title."""

    search_term = get_required_text(
        "Enter title keyword: "
    )

    books = search_books_by_title(search_term)

    if not books:
        print("No books found.")
        return

    print("\nMatching Books:")

    for book in books:
        print(
            f"ID: {book.id} | "
            f"Title: {book.title} | "
            f"Available Copies: {book.available_copies}"
        )


def handle_checkout():
    """Check out a book to a member."""

    books = list_books()

    if not books:
        print("No books found.")
        return

    print("\nBooks:")

    for book in books:
        print(
            f"ID: {book.id} | "
            f"{book.title} | "
            f"Available Copies: {book.available_copies}"
        )

    book_id = get_positive_number("\nBook ID: ")
    member_id = get_positive_number("Member ID: ")

    borrowing = checkout_book(book_id, member_id)

    print(
        f"Book checked out successfully. "
        f"Borrowing ID: {borrowing.id}"
    )


def handle_return():
    """Return a borrowed book."""

    borrowing_id = get_positive_number(
        "Borrowing ID: "
    )

    borrowing = return_book(borrowing_id)

    print(
        f"Book returned successfully. "
        f"Borrowing ID: {borrowing.id}"
    )


def handle_member_borrowings():
    """Display active borrowings for a member."""

    member_id = get_positive_number(
        "Member ID: "
    )

    borrowings = list_member_borrowings(member_id)

    if not borrowings:
        print("No active borrowings.")
        return

    print("\nActive Borrowings:")

    for borrowing in borrowings:
        print(
            f"Borrowing ID: {borrowing.id} | "
            f"Book: {borrowing.book.title} | "
            f"Checkout Date: {borrowing.checkout_date}"
        )


def handle_overdue():
    """Display books checked out more than 14 days ago."""

    overdue_books = list_overdue_books()

    if not overdue_books:
        print("No overdue books found.")
        return

    print("\nOverdue Books:")

    for borrowing in overdue_books:
        print(
            f"Borrowing ID: {borrowing.id} | "
            f"Book: {borrowing.book.title} | "
            f"Member: {borrowing.member.name} | "
            f"Checkout Date: {borrowing.checkout_date}"
        )


def main():
    """Run the Library Management System."""

    init_db()

    while True:

        print("\nLibrary Management System")
        print("1. Add a book")
        print("2. Add a member")
        print("3. Search books")
        print("4. Check out a book")
        print("5. Return a book")
        print("6. View member's borrowings")
        print("7. View overdue books")
        print("8. Exit")

        choice = input(
            "\nChoose an option (1-8): "
        ).strip()

        try:

            if choice == "1":
                handle_add_book()

            elif choice == "2":
                handle_add_member()

            elif choice == "3":
                handle_search_books()

            elif choice == "4":
                handle_checkout()

            elif choice == "5":
                handle_return()

            elif choice == "6":
                handle_member_borrowings()

            elif choice == "7":
                handle_overdue()

            elif choice == "8":
                print("Goodbye!")
                break

            else:
                print(
                    "Invalid choice. Please enter 1-8."
                )

        except ValueError as error:
            print(f"Error: {error}")

        except IntegrityError:
            print(
                "Database error: This ISBN or email may already exist."
            )

        except SQLAlchemyError:
            print(
                "A database error occurred. Please try again."
            )


if __name__ == "__main__":
    main()