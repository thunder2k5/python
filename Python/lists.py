# list, tuple, dictionary, set - data structures in py
# append means to end anything at the end (last)

# 1. LIST - (Mutable - Ediatble post create, can holds heterogenous data (many types, data structures too, size isn't fixed either))

# list = []

students = ["Saptarshi", "Reek", "SD"] #structure of a list

students.append("Arpan") #adds new data at the end by APPENDING -Last pos (needs specififying)
# print(students)
# print(students.pop()) #POP scans the list and takes out the very last data item in it

students.insert(0, "SD") #Insert adds at any position, syntax is POSITION, Data (Position starts from 0)
students.remove("SD") #removes the mentioned data from the list (needs specifiying) - Checks from 0 Position and if matches, it REMOVES the first match

print(students[2:4]) #[2:6] is slicing, cuts out/slices specified chunks of a list, [0:4]. Starts from zero and first number specifies from which to index to cut, last number specifies till how much to slice. No specified value resorts to 0 (beginning) or N (end)

number_of_students = len(students) #len is use dot find how many items are in a list
print(number_of_students)

for student in students:
    print(student) #this for loop runs until students matched and prints all items serially

# Use case to hold many data where duplicates can exist and where we want to add new data as well. Eg: Student Names    