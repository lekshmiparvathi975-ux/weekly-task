# Dictionary to store attendance
attendance = {}


# Function to mark attendance
def mark_attendance():
    name = input("Enter employee name: ")
    status = input("Enter attendance (P/A): ").upper()

    if status == "P" or status == "A":
        if name not in attendance:
            attendance[name] = []
        attendance[name].append(status)
        print("Attendance marked successfully!")
    else:
        print("Invalid input! Enter P or A only.")


# Function to calculate working days
def calculate_working_days(name):
    if name in attendance:
        return attendance[name].count("P")
    else:
        return 0


# Function to generate attendance report
def generate_report():
    print("\n--- Attendance Report ---")
    for name in attendance:
        present_days = calculate_working_days(name)
        total_days = len(attendance[name])
        print("Employee:", name)
        print("Total Days:", total_days)
        print("Present Days:", present_days)
        print("-----------------------")


# Main Program
def main():
    while True:
        print("\n--- Employee Attendance System ---")
        print("1. Mark Attendance")
        print("2. Generate Report")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            mark_attendance()
        elif choice == "2":
            generate_report()
        elif choice == "3":
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")


# Run Program
main()
