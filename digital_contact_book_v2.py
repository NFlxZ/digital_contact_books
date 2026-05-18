""" 

Digital contact book

This program allows user to see the contact book, add, update, search, delete contact.
The user can also quit the program anytime they want.

"""
# Load contact_book from the .txt file
def load_contacts():
    contacts_book = {}
    try: 
        with open("digital_contact_book.txt", "r") as f:
            for text in f:
                name, number = text.split(",")
                contacts_book[name] = number.strip()
            return contacts_book
    except FileNotFoundError:
        return contacts_book

# Saved current contact_book with overwriting the .txt file
def save_contacts(contact_book):
    with open("digital_contact_book.txt", "w") as f:
        for saved_name, saved_contact in contact_book.items():
            f.write(f'{saved_name},{saved_contact}\n')

# Validate name - Reject empty, only spaces, and non-alphabet input
def get_valid_name():
    while True:
        input_name = input("Enter name : ")
        if len(input_name) == 0 or input_name.isspace():
            print("Invalid name")
        # Remove spaces to check only alphabet
        elif input_name.replace(" ","").isalpha() == False:
            print("Name can't have number or symbols")
        else :
            return input_name

# Validate number - Make sure all input is number, starts with 08, and the length is between 4 and 15
def get_valid_number():
    while True :
        input_number = input("Enter number : ")
        if not input_number.isdigit():
            print("Please enter a number")
        elif not input_number.startswith("08") :
            print("Number must started with '08'")
        elif len(input_number) < 4 or len(input_number) > 15:
            print("Number must be between 4 and 15 digits long")
        else :
            return input_number

# Validate choice 
def get_valid_choice():
    while True:
        choice = input(f'---- Action Menu --- \nShow all contacts [1]\nSearch contact [2]\nAdd/update contact [3]\nDelete contact[4]\nQuit [5]\n\n')
        if choice in ["1", "2", "3", "4", "5"]:
            return choice
        else:
            print("Invalid choice\n")

# Display the contact book
def show_contacts(contact_book):
    if len(contact_book) == 0:
        print("\n--- Contact List ---\nContact list is empty\n")
    else :
        print("\n--- Contact List ---")
        for name, number in contact_book.items():
            print(f'{name} : {number}')
        print("\n")

# Search the contacts based on its name
def search_contacts(contact_book):
    input_search = input("Search : ").title()
    if contact_book.get(input_search):
        print(f'\n{input_search} : {contact_book.get(input_search)}\n')
    else :
        print("\nContact doesn't exist\n")

# Add new or update existing contact
def modify_contact(contact_book):
    input_contact_name = get_valid_name()
    input_contact_number = get_valid_number()
    contact_book[input_contact_name.title()] = input_contact_number
    save_contacts(contact_book)
    print("\nContact list has been updated\n")

# Delete contacts, check if the contact is exist before deleting it
def delete_contacts(contact_book):
    input_delete = input("Name : ").title()
    if input_delete in contact_book:
        contact_book.pop(input_delete)
        save_contacts(contact_book)
        print("\nContact has been deleted\n")
    else :
        print("\nContact doesn't exist\n")

# Load contact dict from .txt file
contact_book = load_contacts()

print("Welcome to digital contact book\n")
while True:
    valid_choice = get_valid_choice()
    if valid_choice == "1":
        show_contacts(contact_book)
    elif valid_choice == "2":
        search_contacts(contact_book)
    elif valid_choice == "3":
        modify_contact(contact_book)
    elif valid_choice == "4":
        delete_contacts(contact_book)
    elif valid_choice == "5":
        print("\nExit program successfully")
        break
