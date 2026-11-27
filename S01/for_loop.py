x = 1
y = 2
z = x
print(x-y)

sum = 0
for i in range(1,100,1):
    sum = sum+i

sum2=0
fact = 1
for j in range(1,10,2):
    fact = fact * j
    sum2= sum2 + j
    print("loop", fact)

print(fact)
print (fact +sum2)
