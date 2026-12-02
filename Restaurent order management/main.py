from employee import Employee
from utils import _key
from customer import Customer
from order import Item
from menu import Menu
from restaurant import Restaurant

def input_validation(prompt):
    while True:
        try:
            option = int(input(prompt))
            return option
        except ValueError:
            print("Please enter a numeric number.")

def customer_menu(restaurant):
    print("\n--- Create Account ---")
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    address = input("Address: ")
    customer = Customer(name, phone, email, address)
    restaurant.customers.append(customer)
    print(f"Welcome, {customer.name}!")

    while True:
        print("\n--- Customer Menu ---")
        print("1. View menu")
        print("2. Add item to cart")
        print("3. Remove item from cart")
        print("4. View cart")
        print("5. Pay bill")
        print("0. Back")
        choice = input("Enter option: ")
        
        if choice == "1":
            restaurant.menu.show_items()
        elif choice == "2":
            item_name = input("Item name: ")
            quantity = input_validation("Quantity: ")
            customer.order_item(item_name, restaurant.menu, quantity)
        elif choice == "3":
            customer.remove_order(input("Item name: "))
        elif choice == "4":
            customer.view_cart()
        elif choice == "5":
            if customer.view_cart():
                given_bill = input_validation("Enter the amount: ")
                customer.pay_bill(given_bill, restaurant.menu)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def admin_menu(restaurant):
    while True:
        print("\n--- Admin Menu ---")
        print("1. Add item")
        print("2. Add quantity to an existing item")
        print("3. View items")
        print("4. Delete item")
        print("5. Add employee")
        print("6. View employees")
        print("0. Back")
        choice = input('Enter option: ')

        if choice == "1":
            name = input("Item name: ")
            price = input_validation("Price: ")
            quantity = input_validation("Quantity: ")
            restaurant.menu.add_item(Item(name, price, quantity))
        elif choice == "2":
            name = input("Item name: ")
            quantity = input_validation("Quantity: ")
            restaurant.menu.add_item_quantity(name, quantity)
        elif choice == "3":
            restaurant.menu.show_items()
        elif choice == "4":
            restaurant.menu.delete_item(input("Item name: "))
        elif choice == "5":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            address = input("Address: ")
            age = input_validation("Age: ")
            designation = input("Designation: ")
            salary = input_validation("Salary: ")
            restaurant.add_employee(
                Employee(name, phone, email, address, age, designation, salary)
            )
        elif choice == "6":
            restaurant.show_employees()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def main():
    restaurant = Restaurant("Star")
    while True:
        print("\n=== Restaurant Management System ===")
        print("1. Customer")
        print("2. Admin")
        print("0. Exit")
        choice = input("Choose: ")

        if choice == "1":
            customer_menu(restaurant)
        elif choice == "2":
            admin_menu(restaurant)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


main()
