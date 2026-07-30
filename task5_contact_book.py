"""
CODSOFT Python Programming Internship
Task 5: Contact Book

Features:
- Add contact (name, phone, email, address)
- View all contacts
- Search contact by name or phone
- Update contact
- Delete contact
- Persists data to contacts_data.txt
"""

import os

FILE_NAME = "contacts_data.txt"
SEP = "~"  # separator unlikely to appear in normal data


def load_contacts():
    contacts = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            for line in f:
                line = line.rstrip("\n")
                if not line:
                    continue
                parts = line.split(SEP)
                if len(parts) == 4:
                    contacts.append({
                        "name": parts[0],
                        "phone": parts[1],
                        "email": parts[2],
                        "address": parts[3],
                    })
    return contacts


def save_contacts(contacts):
    with open(FILE_NAME, "w") as f:
        for c in contacts:
            f.write(f"{c['name']}{SEP}{c['phone']}{SEP}{c['email']}{SEP}{c['address']}\n")


def view_contacts(contacts):
    if not contacts:
        print("\nNo contacts saved yet.\n")
        return
    print("\n--- CONTACT LIST ---")
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} | {c['phone']}")
    print()


def add_contact(contacts):
    print("\nEnter contact details:")
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()

    if not name or not phone:
        print("Name and phone are required.\n")
        return

    contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    save_contacts(contacts)
    print("Contact added!\n")


def search_contact(contacts):
    term = input("\nEnter name or phone number to search: ").strip().lower()
    results = [c for c in contacts if term in c["name"].lower() or term in c["phone"]]

    if not results:
        print("No matching contacts found.\n")
        return

    print("\n--- SEARCH RESULTS ---")
    for c in results:
        print(f"Name: {c['name']}")
        print(f"Phone: {c['phone']}")
        print(f"Email: {c['email']}")
        print(f"Address: {c['address']}")
        print("-" * 20)


def find_contact_index(contacts):
    view_contacts(contacts)
    if not contacts:
        return None
    try:
        num = int(input("Enter contact number: "))
        if 1 <= num <= len(contacts):
            return num - 1
    except ValueError:
        pass
    print("Invalid contact number.\n")
    return None


def update_contact(contacts):
    idx = find_contact_index(contacts)
    if idx is None:
        return

    c = contacts[idx]
    print(f"\nUpdating {c['name']} (leave blank to keep current value)")

    name = input(f"Name [{c['name']}]: ").strip()
    phone = input(f"Phone [{c['phone']}]: ").strip()
    email = input(f"Email [{c['email']}]: ").strip()
    address = input(f"Address [{c['address']}]: ").strip()

    if name:
        c["name"] = name
    if phone:
        c["phone"] = phone
    if email:
        c["email"] = email
    if address:
        c["address"] = address

    save_contacts(contacts)
    print("Contact updated!\n")


def delete_contact(contacts):
    idx = find_contact_index(contacts)
    if idx is None:
        return
    removed = contacts.pop(idx)
    save_contacts(contacts)
    print(f"Deleted contact: {removed['name']}\n")


def main():
    contacts = load_contacts()
    menu = """
========== CONTACT BOOK ==========
1. View all contacts
2. Add contact
3. Search contact
4. Update contact
5. Delete contact
6. Exit
===================================
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            view_contacts(contacts)
        elif choice == "2":
            add_contact(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()
