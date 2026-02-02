# Answer key
correct_answers = ['A', 'B', 'C', 'D', 'A']


# Function to validate answers
def validate_answers(student_answers):
    results = []
    for i in range(len(correct_answers)):
        if student_answers[i].upper() == correct_answers[i]:
            results.append(True)
        else:
            results.append(False)
    return results


# Function to calculate score
def calculate_score(results):
    return results.count(True)


# Function to generate grade
def generate_grade(score):
    if score == 5:
        return "A"
    elif score == 4:
        return "B"
    elif score == 3:
        return "C"
    elif score == 2:
        return "D"
    else:
        return "F"


# Main Program
def main():
    student_answers = []

    print("Enter answers for 5 questions (A/B/C/D):")
    for i in range(5):
        ans = input(f"Q{i+1}: ")
        student_answers.append(ans)

    results = validate_answers(student_answers)
    score = calculate_score(results)
    grade = generate_grade(score)

    print("\n--- Exam Result ---")
    print("Correct Answers:", score)
    print("Grade:", grade)


# Run Program
main()
