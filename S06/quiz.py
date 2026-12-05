sum = 0
for i in range(1, 11, 2):
    sum=sum+i

sum_zog=0
for i in range(2, 11, 2):
    sum_zog=sum_zog+i

# print(sum_zog)


sum_zoj = 0
sum_fard = 0
for i in range(1, 11, 1):
    if i%2 == 0:
        sum_zoj+=i

    else:
        sum_fard+=i
        print(sum_fard)

# print(sum_zog-sum_fard)
    


