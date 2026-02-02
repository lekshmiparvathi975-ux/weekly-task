# Core billing function
def core_billing(amount, tax_function):
    tax = tax_function(amount)
    total = amount + tax
    return tax, total


# Tax calculation functions for different regions
def tax_india(amount):
    return amount * 0.18   # 18% GST


def tax_usa(amount):
    return amount * 0.10   # 10% tax


def tax_europe(amount):
    return amount * 0.20   # 20% VAT


# Main Program
def main():
    amount = float(input("Enter bill amount: "))

    print("\nSelect Region:")
    print("1. India")
    print("2. USA")
    print("3. Europe")

    choice = input("Enter choice: ")

    if choice == "1":
        tax, total = core_billing(amount, tax_india)
    elif choice == "2":
        tax, total = core_billing(amount, tax_usa)
    elif choice == "3":
        tax, total = core_billing(amount, tax_europe)
    else:
        print("Invalid choice!")
        return

    print("\n--- Bill Summary ---")
    print("Base Amount:", amount)
    print("Tax:", tax)
    print("Total Payable:", total)


# Run Program
main()
