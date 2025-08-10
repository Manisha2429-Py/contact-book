# Contact Book Application using File Handling

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    with open("contacts.txt", "a") as file:
        file.write(f"{name},{phone},{email}\n")
    print("Contact added successfully!\n")


def view_contacts():
    print("\nAll Contacts:")
    try:
        with open("contacts.txt", "r") as file:
            lines = file.readlines()
            if not lines:
                print("No contacts found.\n")
                return
            for line in lines:
                name, phone, email = line.strip().split(',')
                print(f"Name: {name}, Phone: {phone}, Email: {email}")
    except FileNotFoundError:
        print("No contacts file found. Add a contact first.\n")


def search_contact():
    search_name = input("Enter name to search: ").lower()
    found = False

    try:
        with open("contacts.txt", "r") as file:
            for line in file:
                name, phone, email = line.strip().split(',')
                if search_name in name.lower():
                    print(f"Name: {name}, Phone: {phone}, Email: {email}")
                    found = True
    except FileNotFoundError:
        print("No contacts file found.\n")

    if not found:
        print("No contact found with that name.\n")


def main():
    while True:
        print("\n--- Contact Book Menu ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if _name_ == "_main_":
    main()