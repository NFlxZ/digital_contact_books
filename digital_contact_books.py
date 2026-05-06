contacts_book = {
    
}

def get_valid_name():
    while True:
        input_name = input("Enter name : ")
        if len(input_name) == 0 or input_name.isspace():
            print("Invalid name")
        elif input_name.replace(" ","").isalpha() == False:
            print("Name can't have number or symbols")
        else :
            return input_name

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

def show_contacts(contacts_book):
    if len(contacts_book) == 0:
        print("\n--- Contact List ---\nContact list is empty\n")
    else :
        print("\n--- Contact List ---")
        for name, number in contacts_book.items():
            print(f'{name} : {number}')
        print("\n")

def search_contacts(contacts_book):
    input_search = input("Search : ").title()
    if contacts_book.get(input_search):
        print(f'\n{input_search} : {contacts_book.get(input_search)}\n')
    else :
        print("\nContact doesn't exist\n")

def add_contacts(contacts_book):
    input_contacts_name = get_valid_name()
    input_contacts_number = get_valid_number()
    contacts_book[input_contacts_name.title()] = input_contacts_number
    print("\nNew contact added successfully\n")

def delete_contacts(contacts_book):
    input_delete = input("Name : ").title()
    if input_delete in contacts_book:
        contacts_book.pop(input_delete)
        print("\nContact has been deleted\n")
    else :
        print("\nContact doesn't exist\n")

def get_valid_choice():
    while True:
        choice = input(f'Show contacts [1]\nSearch contacts [2]\nAdd/update contact [3]\nDelete contact[4]\nQuit [5]\n')
        if choice in ["1", "2", "3", "4", "5"]:
            return choice
        else:
            print("Invalid choice\n")

print("Welcome to digital contact book\n")
while True:
    valid_choice = get_valid_choice()
    if valid_choice == "1":
        show_contacts(contacts_book)
    elif valid_choice == "2":
        search_contacts(contacts_book)
    elif valid_choice == "3":
        add_contacts(contacts_book)
    elif valid_choice == "4":
        delete_contacts(contacts_book)
    elif valid_choice == "5":
        print("\nExit program successfully")
        break
