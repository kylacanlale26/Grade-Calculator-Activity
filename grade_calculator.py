#Nisperos, Joy M.
#Lacanlale, Kyla G.

# function, block of code that runs when called.
# We use function to organize the program.
def grade_calculator():

    # List of subjects
    # Unlike a variable that holds only one value, a list is a container that can grow as you add more items.

    subjects = ["Rizal", "P.E.", "Webdev","Math", "Science", "English"]

    # Empty list for grades
    grades = [] # where you can store information later but empty for now.
   

    # Ask student to enter grades
    for subject in subjects:
        # Keep asking until valid input is received
        while True:
            grade = float(input(f"Enter grade in {subject}: "))

            if 0 <= grade <= 100:
                grades.append(grade)
                break  # Exit the while loop and move to next subject
            else:
                print(f"Invalid grade! Please enter 0 to 100 only for {subject}.")

    # tuple is like a list but cannot be changed after it is created. 
    # We use tuple to store grades because they should not be modified.
    grades_tuple = tuple(grades)

    # Compute average
    # sum adds up every number inside your tuple.
    # len counts how many items are in the tuple.
    average = sum(grades_tuple) / len(grades_tuple)

    # Show grades
    print("\nGrades:")
    for i in range(len(subjects)):
        print(f"{subjects[i]} : {grades_tuple[i]}")

    # Show average
    print(f"Average: {average:.2f}")  # formats the average to 2 decimal places

    # Check result, this allows you to check multiple conditions.
    if average > 100:
        print("Invalid!")
    elif average >= 75:
        print("Passed")
    else:
        print("Failed")

# Call the function
# It keeps the "instructions" (the function) separate from the "action" (the call).
grade_calculator()