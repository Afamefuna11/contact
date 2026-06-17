# Command-line Contact Book

contacts = {}


# Add Contact
def add_contact():
    name = input("Enter contact name: ").title()

    if name in contacts:
        choice = input("Contact already exists. Overwrite? (yes/no): ").lower()
        if choice != "yes":
            print("Contact not overwritten.")
            return

    phone = input("Enter phone number: ")
    email = input("Enter email address: ")
    city = input("Enter city: ").title()

    contacts[name] = {
        "phone": phone,
        "email": email,
        "city": city
    }

    print(f"{name} saved successfully!")


# Search Contact (partial match)
def search_contact():
    query = input("Enter name to search: ").lower()

    found = False

    for name, details in contacts.items():
        if query in name.lower():
            print(f"Name: {name}")
            print(f"Phone: {details['phone']}")
            print(f"Email: {details['email']}")
            print(f"City: {details['city']}")
            found = True

    if not found:
        print("No matching contacts found.")


# Update Contact
def update_contact():
    name = input("Enter contact name to update: ").title()

    if name in contacts:
        print("Leave field blank to keep current value.")

        phone = input("New phone number: ")
        email = input("New email: ")
        city = input("New city: ").title()

        if phone:
            contacts[name]["phone"] = phone
        if email:
            contacts[name]["email"] = email
        if city:
            contacts[name]["city"] = city

        print("Contact updated successfully!")

    else:
        print("Contact not found.")


# Delete Contact
def delete_contact():
    name = input("Enter contact name to delete: ").title()

    if name in contacts:
        confirm = input(f"Are you sure you want to delete {name}? (yes/no): ").lower()

        if confirm == "yes":
            del contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Deletion cancelled.")
    else:
        print("Contact not found.")


# View All Contacts (sorted)
def view_contacts():
    if not contacts:
        print("No contacts available.")
        return

    print("===== ALL CONTACTS =====")

    for name in sorted(contacts.keys()):
        details = contacts[name]
        print(f"Name : {name}")
        print(f"Phone: {details['phone']}")
        print(f"Email: {details['email']}")
        print(f"City : {details['city']}")


# Main Menu Loop
while True:
    print("===== CONTACT BOOK MENU =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View All Contacts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        search_contact()

    elif choice == "3":
        update_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        view_contacts()

    elif choice == "6":
        print("Goodbye! Contact book closed.")
        break

    else:
        print("Invalid choice. Try again.")