# contact_manager.py

class Contact:
    """Represents a contact."""

    _id_counter = 1

    def __init__(self, first_name, last_name, email, phone=None):

        if not first_name:
            raise ValueError("First name is required.")

        if not last_name:
            raise ValueError("Last name is required.")

        if not email:
            raise ValueError("Email is required.")

        self.id = Contact._id_counter
        Contact._id_counter += 1

        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.favorite = False

    def __str__(self):
        return (
            f"ID: {self.id} | "
            f"{self.first_name} {self.last_name} | "
            f"Email: {self.email} | "
            f"Phone: {self.phone} | "
            f"Favorite: {self.favorite}"
        )


# Contact storage
contacts = []


def add_contact(first_name, last_name, email, phone=None):
    """
    Create and add a new contact.
    Email must be unique.
    """

    if find_contact(email):
        print(f"Error: {email} already exists.")
        return False

    contact = Contact(first_name, last_name, email, phone)
    contacts.append(contact)

    print(f"Added: {contact.first_name} {contact.last_name}")
    return True


def list_contacts():
    """
    Display all contacts sorted by last name.
    """

    sorted_contacts = sorted(
        contacts,
        key=lambda contact: contact.last_name.lower()
    )

    print("\n----- CONTACT LIST -----")

    if not sorted_contacts:
        print("No contacts found.")
        return

    for contact in sorted_contacts:
        print(contact)


def find_contact(email):
    """
    Find a contact by email.
    """

    for contact in contacts:
        if contact.email.lower() == email.lower():
            return contact

    return None


def update_phone(email, new_phone):
    """
    Update a contact's phone number.
    """

    contact = find_contact(email)

    if contact:
        contact.phone = new_phone
        print(f"Updated phone for {email}")
        return True

    print("Contact not found.")
    return False


def toggle_favorite(email):
    """
    Toggle favorite status.
    """

    contact = find_contact(email)

    if contact:
        contact.favorite = not contact.favorite

        print(
            f"Favorite status for {email}: "
            f"{contact.favorite}"
        )
        return True

    print("Contact not found.")
    return False


def delete_contact(email):
    """
    Remove a contact by email.
    """

    contact = find_contact(email)

    if contact:
        contacts.remove(contact)
        print(f"Deleted: {email}")
        return True

    print("Contact not found.")
    return False


# ==================================================
# DEMONSTRATION
# ==================================================

print("\nADDING CONTACTS\n")

add_contact(
    "John",
    "Smith",
    "john.smith@email.com",
    "555-1111"
)

add_contact(
    "Sarah",
    "Johnson",
    "sarah.johnson@email.com",
    "555-2222"
)

add_contact(
    "Michael",
    "Brown",
    "michael.brown@email.com",
    "555-3333"
)

add_contact(
    "Emily",
    "Davis",
    "emily.davis@email.com"
)

add_contact(
    "David",
    "Wilson",
    "david.wilson@email.com",
    "555-4444"
)

# READ
print("\nINITIAL CONTACTS")
list_contacts()

# FIND
print("\nFIND CONTACT")

contact = find_contact("emily.davis@email.com")

if contact:
    print(contact)

# UPDATE
print("\nUPDATE PHONE")
update_phone(
    "emily.davis@email.com",
    "555-9999"
)

# TOGGLE FAVORITES
print("\nTOGGLE FAVORITES")
toggle_favorite("john.smith@email.com")
toggle_favorite("emily.davis@email.com")

# DELETE
print("\nDELETE CONTACT")
delete_contact("david.wilson@email.com")

# READ AGAIN
print("\nFINAL CONTACT LIST")
list_contacts()