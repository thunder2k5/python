# for, while

#for syntax 1. instance (variable) and then 2. condition (how long will it work, prespecified?)

for i in range(10): # print numbers from 0 to 9 (10 is not included)
    print(i) # i means the variable that is being used to iterate through the range of numbers, in this case 0-9

for i in range(2, 10, 2): #range(2,10.2) where 2 - starting value, 10 = how far the range is, 2 = gaps
    print(i)

# while syntax 1. instance (variable/details) and then 2. condition (runs until a condition isnt met thus it aint prespecified)
a=10 
while(a!=0): #run as long as a isnt 0
    print("Hey!") #infinitely runs as a is never gonna be 0
    a -= 1  #this being in the loop subtracts -1 from a = 10 after every iteration/loop until a = 0 and then while loop ends.
# in total 10 heys will be printed

#Statements inside FOR loop (break, continue
#break: if conditional if inside a for loop is met, it immediately ends the program
for i in range(1, 10, 2): #print odd numbers starting from ONE to TEN, with a gap of TWO digits
    if i == 3: #as soon as i IS EQUAL to 3
        break;
    print(i) #code ends as i == 3 and prints only output as 1