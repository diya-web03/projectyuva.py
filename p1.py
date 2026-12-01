 num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operator = input("Enter an operator (+, -, *, /): ").strip()

    if operator == '+':
        result = num1 + num2
        print(f"Result: {num1} + {num2} = {result}")
    elif operator == '-':
        result = num1 - num2
        print(f"Result: {num1} - {num2} = {result}")
    elif operator == '*':
        result = num1 * num2
        print(f"Result: {num1} * {num2} = {result}")
    elif operator == '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"Result: {num1} / {num2} = {result}")
    else:
        print("Invalid operator entered.")
except ValueError:
    print("Error: Please enter valid numbers.")

 Part 3: Student Grade Calculator

def calculate_grades():
    print("Enter marks for 5 subjects (out of 100):")
    subjects = ["Subject 1", "Subject 2", "Subject 3", "Subject 4", "Subject 5"]
    marks = []
    
    for sub in subjects:
        while True:
            try:
                mark = float(input(f"{sub}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Please enter a valid mark between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    total = sum(marks)
    percentage = (total / 500) * 100
    
    # Determine Grade
    if percentage >= 90:
        grade = 'A'
    elif percentage >= 80:
        grade = 'B'
    elif percentage >= 70:
        grade = 'C'
    elif percentage >= 50:
        grade = 'D'
    else:
        grade = 'Fail'
        
    print("\n--- Results Summary ---")
    print(f"Total Marks Obtained: {total:.2f} / 500")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

calculate_grades()
    
