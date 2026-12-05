def fact(n):
    a = 1
    for i in range(1, n+1):
        a*=i
    return a


sum = 0
for i in range(2, 11, 2):
    print(f"fact({i}) :  {fact(i)}")
    sum= sum + fact(i)

print("sum : ", sum)


    
