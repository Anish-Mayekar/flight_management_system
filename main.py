from database.connection import initialize_database
from auth.admin_auth import authenticate
from carrier.add_carrier import add_carrier
from carrier.edit_carrier import edit_carrier

def main_menu():
    while True:
        print("\n===== Welcome to AMS Application =====")
        print("1. Add Carrier")
        print("2. Edit Carrier")
        print("3. Remove Carrier")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3"]:
            if not authenticate():
                continue

        if choice == "1":
            add_carrier()
        elif choice == "2":
            edit_carrier()
        elif choice == "3":
            print("Delete feature will be added next.")
        elif choice == "0":
            print("Exiting AMS...")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    initialize_database()
    main_menu()
