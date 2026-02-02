# Function to input units consumed
def input_units():
    units = float(input("Enter units consumed: "))
    return units


# Function to calculate bill using slab rates
def calculate_bill(units):
    bill = 0

    if units <= 100:
        bill = units * 1.5
    elif units <= 200:
        bill = (100 * 1.5) + (units - 100) * 2.5
    else:
        bill = (100 * 1.5) + (100 * 2.5) + (units - 200) * 4.0

    return bill


# Function to generate bill summary
def generate_summary(units, bill):
    print("\n--- Electricity Bill Summary ---")
    print("Units Consumed:", units)
    print("Total Bill Amount: ₹", bill)


# Main Program
def main():
    units = input_units()
    bill = calculate_bill(units)
    generate_summary(units, bill)


# Run Program
main()
