class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, name, phone_number):
        contact = {'Name': name, 'Phone Number': phone_number}
        self.contacts.append(contact)
        print(f"Contact {name} added successfully.")

    def view_contacts(self):
        if not self.contacts:
            print("Contact book is empty.")
        else:
            print("Contacts:")
            for contact in self.contacts:
                print(f"Name: {contact['Name']}, Phone Number: {contact['Phone Number']}")

    def search_contact(self, name):
        for contact in self.contacts:
            if contact['Name'].lower() == name.lower():
                print(f"Contact found - Name: {contact['Name']}, Phone Number: {contact['Phone Number']}")
                return
        print(f"Contact with name '{name}' not found.")

    def delete_contact(self, name):
        for contact in self.contacts:
            if contact['Name'].lower() == name.lower():
                self.contacts.remove(contact)
                print(f"Contact {name} deleted successfully.")
                return
        print(f"Contact with name '{name}' not found.")

def main():
    contact_book = ContactBook()

    while True:
        print("\nContact Book Menu:")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit\n\n")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            name = input("Enter contact name: ")
            phone_number = input("Enter contact phone number: ")
            contact_book.add_contact(name, phone_number)
        elif choice == '2':
            contact_book.view_contacts()
        elif choice == '3':
            name = input("Enter contact name to search: ")
            contact_book.search_contact(name)
        elif choice == '4':
            name = input("Enter contact name to delete: ")
            contact_book.delete_contact(name)
        elif choice == '5':
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
