# Set - Mutable but cannot hold duplicates, non-indexable (position is not fixed)
# Set = {}

# students = {"Saptarshi", "SD", "Reek"}

# students.add("Saptarshi") #checks all values, as a match exists nothing happens

# print(students)

primes1 = {1,2,3,5,7}

primes2 = {3,5,7,11,13}

# primes3 = (primes1 & primes2) # & = Intersection (Sets in Math), compares aforementions two sets and returns the common values among the two sets

# print(primes3) # returns matching/common values from prime 1 and prime 2 set

primes4 = (primes2 | primes1) # | = Union (Sets in math), combines both values and adds in ANY missing values from both prime sets

# print(primes4)

# primes5 = (primes2-primes1) # - (Difference/Minus Sign) = Just subtracts whats matching and returns whats not there

# print(primes5)

primes4.add(17) #as tuple is not indexable, this ADD can add the data anywhere in the jumbled tuple shuffle
primes4.pop() #as tuple is jumbled and not indexable, POP directly removes the front
primes4.remove(17) #remove is viable if you want control over which specific data to remove from the tuple
print(primes4) 

# Use case to hold many data where duplicates cannot exist and where can want to add new data but will have to bear with random jumbling. Eg: Student Names   