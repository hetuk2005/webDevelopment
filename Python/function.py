# 1. Function
# pie = 3.14 # Global Variable

# def circle(r): # Argument Function
#     return 2*pie*r

# print(circle(5)) # Parameter passed

# 2. Recursion

# Fibonacci Series

def feb(n):
    if n <= 1:
        return n
    return feb(n-1)+feb(n-2)

print(feb(7))
t = 7
for i in range(t):
    print(feb(i), end =" ")
    