# Shopping cart stored as dictionary
cart = {}


# Function to add items
def add_item():
    item = input("Enter item name: ")
    price = float(input("Enter item price: "))
    cart[item] = price
    print("Item added successfully!")


# Function to remove items
def remove_item():
    item = input("Enter item name to remove: ")
    if item in cart:
        del cart[item]
        print("Item removed successfully!")
    else:
        print("Item not found!")


# Function to calculate total bill
def calculate_total():
    return sum(cart.values())


# Function to apply discount
def apply_discount(total):
    if total >= 1000:
        return total * 0.90   # 10% discount
    else:
        return total


# Main Program
def main():
    while True:
        print("\n--- Shopping Cart Menu ---")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. View Total Bill")
        print("4. Apply Discount")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_item()
        elif choice == "2":
            remove_item()
        elif choice == "3":
            total = calculate_total()
            print("Total Bill:", total)
        elif choice == "4":
            total = calculate_total()
            final_amount = apply_discount(total)
            print("Final Amount after Discount:", final_amount)
        elif choice == "5":
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice!")


# Run program
main()
