contacts = []  # List to store contact details

def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("Successfully added the Contact\n")

def view_contacts():
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts found\n")
        return

    index = 1
    for contact in contacts:
        print(str(index) + ". " + contact["name"] + " - " + contact["phone"])
        index += 1
    print()

def search_contact():
    print("\n--- Search Contact ---")
    key = input("Enter Name or Phone to search: ")

    found = False
    for contact in contacts:
        if contact["name"] == key or contact["phone"] == key:
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"], "\n")
            found = True
            break

    if not found:
        print("Contact not found\n")

def update_contact():
    print("\n--- Update Contact ---")
    name = input("Enter name of the contact you want to update: ")

    for contact in contacts:
        if contact["name"] == name:
            print("Enter new details (press Enter to skip):")
            new_phone = input("New Phone Number: ")
            new_email = input("New Email: ")
            new_address = input("New Address: ")

            if new_phone != "":
                contact["phone"] = new_phone
            if new_email != "":
                contact["email"] = new_email
            if new_address != "":
                contact["address"] = new_address

            print("Contact updated successfully\n")
            return

    print("Contact not found\n")

def delete_contact():
    print("\n--- Delete Contact ---")
    name = input("Enter name of the contact you want to delete: ")

    for contact in contacts:
        if contact["name"] == name:
            contacts.remove(contact)
            print("Contact deleted successfully\n")
            return

    print("Contact not found\n")

def menu():
    while True:
        print("==== Contact Book Menu ====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice(1/2/3/4/5/6): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice\n")

menu()
