"""Manage contacts in a text file using a menu."""
# Names are compared without case so duplicates cannot differ only by capitalization.
CONTACTS_FILE = "contacts.txt"

def load_contacts():
    try:
        with open(CONTACTS_FILE, "r", encoding="utf-8") as file:
            contacts = []
            for line in file:
                parts = line.strip().split(",", 1)
                if len(parts) == 2:
                    contacts.append((parts[0].strip(), parts[1].strip()))
            return contacts
    except FileNotFoundError:
        return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w", encoding="utf-8") as file:
        for name, phone in contacts:
            file.write(f"{name},{phone}" + "\n")

while True:
    print("1. Add")
    print("2. Search")
    print("3. Delete")
    print("4. List")
    print("5. Exit")
    choice = input("Choose: ")
    contacts = load_contacts()
    if choice == "1":
        name = input("Name: ").strip()
        phone = input("Phone: ").strip()
        if any(existing_name.lower() == name.lower() for existing_name, _ in contacts):
            print("Duplicate name")
        else:
            contacts.append((name, phone))
            save_contacts(contacts)
            print("Added")
    elif choice == "2":
        query = input("Search: ").strip().lower()
        matches = [(name, phone) for name, phone in contacts if query in name.lower()]
        print(matches if matches else "No matches")
    elif choice == "3":
        name = input("Name to delete: ").strip().lower()
        kept = [(n, p) for n, p in contacts if n.lower() != name]
        save_contacts(kept)
        print("Deleted")
    elif choice == "4":
        for name, phone in sorted(contacts, key=lambda item: item[0].lower()):
            print(f"{name},{phone}")
    elif choice == "5":
        break
    else:
        print("Invalid choice")
