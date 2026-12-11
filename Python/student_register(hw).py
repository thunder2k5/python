# 1. Add_Student - Add New students
# 2. Show_Students - Show all students 
# 3. Search_Student - Search particular student (for loop = from the list of students then compare name key to find value a.k.a NAME of STUDENT)
# 4. Find highest scorer
# 5. Find grade
# 6. Find unique cities from where students are from 

#Dict - Name, age, marks, grade, city (one student)
# List - many dictionaries 

# H.W starts from here
# List to store student dictionaries
students = []

# Tuple of immutable (minimum_marks, grade_label) pairs
grade_rules = (
    (90, "A+"),
    (80, "A"),
    (70, "B"),
    (60, "C"),
    (50, "D"),
    (0, "F"),
)

while True:
    print("\n===============================")
    print("     STUDENT RECORD MANAGER")
    print("===============================")
    print("1. Add Students")
    print("2. Show All Students")
    print("3. Search Student by Name")
    print("4. Find Topper")
    print("5. Find Grades")
    print("6. Unique Cities & Count")
    print("7. Exit")
    print("===============================")

    choice = input("Enter your choice (1-7): ").strip()

    if choice == "1":
        while True:
            name = input("Enter student name: ").strip()
            while not name:
                print("Name cannot be empty.")
                name = input("Enter student name: ").strip()

            while True:
                try:
                    age = int(input("Enter age: "))
                    if age <= 0:
                        print("Age must be a positive number.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid integer for age.")

            while True:
                try:
                    marks = float(input("Enter marks (0-100): "))
                    if not (0 <= marks <= 100):
                        print("Marks must be between 0 and 100.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid number for marks.")

            city = input("Enter city: ").strip().title()
            while not city:
                print("City cannot be empty.")
                city = input("Enter city: ").strip().title()

            student = {
                "name": name,
                "age": age,
                "marks": marks,
                "city": city,
            }
            students.append(student)
            print(f"Added record for '{name}'.")

            more = input("Add another student? (y/n): ").strip().lower()
            if more != "y":
                break

    elif choice == "2":
        if not students:
            print("\nNo student records found.")
        else:
            print("\n--- All Student Records ---")
            for idx, student in enumerate(students, start=1):
                print(
                    f"{idx}. Name: {student['name']} | "
                    f"Age: {student['age']} | "
                    f"Marks: {student['marks']} | "
                    f"City: {student['city']}"
                )

    elif choice == "3":
        if not students:
            print("\nNo student records available to search.")
        else:
            query = input("Enter student name to search: ").strip().lower()
            if not query:
                print("Search query cannot be empty.")
            else:
                matches = [s for s in students if query in s["name"].lower()]
                if not matches:
                    print(f"No student found matching '{query}'.")
                else:
                    print(f"\n--- Search Results ({len(matches)}) ---")
                    for student in matches:
                        print(
                            f"Name: {student['name']} | "
                            f"Age: {student['age']} | "
                            f"Marks: {student['marks']} | "
                            f"City: {student['city']}"
                        )

    elif choice == "4":
        if not students:
            print("\nNo student records available.")
        else:
            highest_marks = max(s["marks"] for s in students)
            toppers = [s for s in students if s["marks"] == highest_marks]
            print("\n--- Topper(s) ---")
            for topper in toppers:
                print(
                    f"Name: {topper['name']} | "
                    f"Marks: {topper['marks']} | "
                    f"Age: {topper['age']} | "
                    f"City: {topper['city']}"
                )

    elif choice == "5":
        if not students:
            print("\nNo student records available.")
        else:
            print("\n--- Student Grades ---")
            for student in students:
                grade = "F"
                for min_marks, g in grade_rules:
                    if student["marks"] >= min_marks:
                        grade = g
                        break
                print(
                    f"Name: {student['name']} | "
                    f"Marks: {student['marks']} | "
                    f"Grade: {grade}"
                )

    elif choice == "6":
        if not students:
            print("\nNo student records available.")
        else:
            unique_city_set = {student["city"] for student in students}
            print("\n--- Unique Cities ---")
            for city in sorted(unique_city_set):
                print(f"- {city}")
            print(f"Total unique cities: {len(unique_city_set)}")

    elif choice == "7":
        print("Exiting Student Record Manager. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 7.")