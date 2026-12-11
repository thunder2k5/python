# Tuple - Immutable (NOT editable post creation, cannot hold duplicate values) 
# tuple = ()

grades = (("A", 90), ("B", 80), ("C", 70), ("D", 60), ("E",50), ("F", 0)) #usually used strict, fixed data

# can hold a tuple inside a tuple, HERE ("A", 90) is a tuple inside GRADES tuple and says A means 90

student_marks = int(input("Enter your marks: "))

for grade, marks in grades:
    if(student_marks>marks):
        print(f"You have attained: {grade}")
    else:
        print("Not Graded")

# Use case to hold many data where NO duplicates can exist and where we do not want to add new data at any cost. Eg: Grades like ABCDEF