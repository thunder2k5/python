# def greet():
#    print("Hello")
    
# greet()

# def add():
#    a=10
#    b=20
#    print(a+b)
    
# add()
#def subtract():
#    a=int(input("Enter the first number: ")) 
 #   b=int(input("Enter the second number: "))
#    print("The difference between the first and the second number is: ", a-b)

# subtract()
# variables inside a function are user defined 
# variables outside of a function are global 
def square(a=10): #inside the function parameter (the bracket) it becomes the default value
    print(a**2)
    
square(20)
