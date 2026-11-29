def count_mazrab(x):
    count = 0
    for i in range(2,x):
        if x % i == 0:
            count = count + 1
    return count

for i in range(1,100):
    c = count_mazrab(i)
    if 0 == c:
        print(i)

# c = count_mazrab(25)
# print(c)    