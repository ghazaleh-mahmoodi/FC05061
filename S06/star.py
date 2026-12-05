x = 12
y = 7

print(f"x+y =  {x+y}")
print(f"x-y =  {x-y}")
print(f"x*y =  {x*y}")
print(f"x/y =  {x/y}")
print(f"x%y =  {x%y}")
print(f"x//y = {x//y}")

print("0"*8)
print(5+5)
print("5"+"5")

n = 5
for i in range(1, n):
    print("*"*n)

for i in range(1, n):
    print("*"*i)

for i in range(n, 1, -1):
    print("*"*i)

for i in range(1, n):
    print(" "*(n-i), "*"*i)