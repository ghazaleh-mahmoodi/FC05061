i = 1
a = 0
b = 1
while i < 15:
    a = a + b + 1
    b = a + b - 1
    print(a)
    print(b)
    i = i + 1