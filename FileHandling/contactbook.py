def save_contact():
    with open("contacts.txt", "a") as file:
        name = input("Enter name:")
        phone = input("Enter number:")
        file.write(name + "," + phone + "\n")

def search_contact():
    search_name = input("Enter name to search:")
    try:
        with open("contacts.txt", "r") as file:
            found = False
            for line in file:
                name, phone = line.strip().split(",")

                if name.lower() == search_name.lower():
                    print("Name:", name)
                    print("Phone:", phone)
                    found = True

            if not found:
                print("Contact not found......")

    except FileNotFoundError:
        print("No contacts found. Please save a contact first.")
            
def display_contact():
    try:
        with open("contacts.txt", "r") as file:
            print("\nContacts:")
            print(file.read())

    except FileNotFoundError:
        print("No contacts found. Please save a contact first.")

while True:
    print("\nContact list:")
    print("1.Save Contact")
    print("2.Display Contact:")
    print("3,Search Contact:")
    print("4.Exit")

    choice = input()

    if choice =="1":
        save_contact()

    if choice =="2":
        display_contact()

    if choice =="3":
        search_contact()

    if choice =="4":
        print("Tata Bye.....")
        break

    