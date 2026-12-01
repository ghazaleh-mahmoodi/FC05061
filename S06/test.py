n = input("enter your number : ")

for i in range(1, n):
    if i%2 == 0 and (i%3 == 0 or i%5 == 0) :
        print(i)
    if i%6==0 or i%10 ==0:
        print(i)

n = 6
for x in range(1, n+1):
    for y in range(1, x):
        if x+y == n:
            print(x, y)