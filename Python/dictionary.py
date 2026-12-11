# Dictionary works like a key value pair, can hold different types (heterogenous data), mutable (editable post creation)
#Dictionary = {"Key":"Value"}, {"Key":"Value"} where Key holds One Value in one bit

#lst = [] #empty list 

student1 = {"Name": "Saptarshi", "Course": "BCA", "Mobile": 900000000, "Grade":"A"}
student2 = {"Name": "ABCD", "Course": "BCA", "Mobile": 890000000, "Grade":"A"}
student3 = {"Name": "XYZ", "Course": "BCA", "Mobile": 820000000, "Grade":"C"}

#lst.append(student1) #adds student1's keys with values
#lst.append(student2) # ""
#lst.append(student3) # ""

#print(lst)
print(student1.get("Grade")) #To find a particular dictionary's Key's value, we should use get function in PRINT, followed by the Key name in quotations
print(student1.keys()) #To find a particular dictionary's every key, then key function is used
print(student1.values()) #To find a particular dictionary's every value, then value function is used

#for item in student1.keys(): #FOR EVERY ITEM (vALUES) IN STUDENT1 DICTIONARY,
#    print(student1.get(item)) #fetches all values from the keys of dictionary student1 - method 1
#    print(item) #method 2

student1["Mobile"] = 910000000 # to change a key's value, this is used (checks if key exists then if values exists, if they are then edits it)
student1["Age"] = 21 # as AGE key didnt exist and neither did its value, first Key is made then the value "21" is assigned to it

print(student1)