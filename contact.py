import json
import os

CONTACTS_FILE = "contacts.json"



def load_contacts():
    """Load contacts from a JSON file."""
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            return json.load(file)
    return []

def save_contacts(contacts):
    """Save contacts to a JSON file."""
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

def display_contacts(contacts):
    """Display all saved contacts."""
    if not contacts:
        print("\nNo contacts found.")
        return
    print("\nContact List:")
    print("-" * 40)
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")
        print("-" * 40)

def add_contact(contacts):
    """Add a new contact."""
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()
    
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print(f"\n✅ Contact '{name}' added successfully!")

def edit_contact(contacts):
    """Edit an existing contact."""
    display_contacts(contacts)
    if not contacts:
        return
    
    try:
        index = int(input("Enter the number of the contact to edit: ")) - 1
        if index < 0 or index >= len(contacts):
            print("Invalid selection.")
            return
        
        contact = contacts[index]
        print("\nLeave a field blank to keep the current value.")
        new_name = input(f"New name ({contact['name']}): ").strip()
        new_phone = input(f"New phone ({contact['phone']}): ").strip()
        new_email = input(f"New email ({contact['email']}): ").strip()

       
        if new_name:
            contact['name'] = new_name
        if new_phone:
            contact['phone'] = new_phone
        if new_email:
            contact['email'] = new_email

        save_contacts(contacts)
        print("\n✅ Contact updated successfully!")

    except ValueError:
        print("Please enter a valid number.")

def delete_contact(contacts):
    """Delete a contact."""
    display_contacts(contacts)
    if not contacts:
        return
    
    try:
        index = int(input("Enter the number of the contact to delete: ")) - 1
        if index < 0 or index >= len(contacts):
            print("Invalid selection.")
            return
        
        removed = contacts.pop(index)
        save_contacts(contacts)
        print(f"\n🗑️ Contact '{removed['name']}' deleted successfully!")
    except ValueError:
        print("Please enter a valid number.")



def main():
    contacts = load_contacts()
    
    while True:
        print("\n📞 Contact Management System")
        print("----------------------------")
        print("1. View Contacts")
        print("2. Add Contact")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            display_contacts(contacts)
        elif choice == "2":
            add_contact(contacts)
        elif choice == "3":
            edit_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
