# and
a = 10
b = 20
c = 10

# and
print(a!=b and a!=c) #false as both are equal to a, thus one condition is false so the whole statement is false

#or
print(a!=b or a!=c) #true as one condition is true (a!=b) thus the whole statement is true

#not
print(not(a!=b)) #false as a!=b is true but not makes it false

#test
m = 12.9
n = 12
o = -12
p = 1 
print(n == (m//1) and n==o*(-1)) # n IS EQUAL to 12 as m//1 yields 12 via floor division so ONE condition is satisfied and o*(-1) is 12 which is EQUAL TO n thus this is true as well)
#both are true so its true

print((n*(-1)/o) == p or (n%2) == p) # n*-1 = -12 which gives 1 when -12/-12 making it equal to p (1) (one cond satisfied), n%2 has remainder 3 which isnt equal to 3 != 1
# its true as one condition is true 
