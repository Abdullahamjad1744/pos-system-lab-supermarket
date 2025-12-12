from pos import checkout
from inventory import (
    show_inventory,
    check_expired_items,
    check_near_expiry,
    low_stock_alert,
)

def menu():
    while True:
        print("\n=== LAB SUPERMARKET SYSTEM ===")
        print("1. Checkout (POS)")
        print("2. View Inventory")
        print("3. Low Stock Alerts")
        print("4. Check Expired Items")
        print("5. Items Near Expiry")
        print("6. Exit")

        choice = input("Select option: ")

        if choice == "1":
            checkout()
        elif choice == "2":
            show_inventory()
        elif choice == "3":
            low_stock_alert()
        elif choice == "4":
            check_expired_items()
        elif choice == "5":
            check_near_expiry()
        elif choice == "6":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    menu()
