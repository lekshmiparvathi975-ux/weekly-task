# Function to input marks
def input_marks():
    marks = []
    for i in range(1, 6):
        m = float(input(f"Enter marks for subject {i}: "))
        marks.append(m)
    return marks


# Function to calculate total and average
def calculate_total_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average


# Function to assign grade
def assign_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"


# Function to display result
def display_result(marks, total, average, grade):
    print("\n------ Student Result ------")
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Average:", average)
    print("Grade:", grade)


# Main Program
def main():
    marks = input_marks()
    
    total, average = calculate_total_average(marks)
    
    grade = assign_grade(average)
    
    display_result(marks, total, average, grade)


# Run program
main()
