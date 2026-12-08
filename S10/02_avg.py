# def avg(grades):
#     sum = 0

#     for g in grades:
#         sum+=g

#     for i in range(len(grades)):
#         sum+=grades[i]

#     return sum/len(grades)

# def avg_weight(grades, weights):
#     sum = 0
#     sum_w = 0
#     for i in range(len(grades)):
#         sum_w+=weights[i]
#         sum+=grades[i]*weights[i]

#     avg = sum/sum_w
#     return avg



# def above_17(scores):
#     count = 0
#     for s in scores:
#         if s > 17:
#             count+=1

#     for i in range(len(scores)):
#         if scores[i] > 17:
#             count+=1

#     return count

def highest_score(scores):
    max = scores[0]
    for s in scores:
        if max < s:
            max = s
    return max

def insert_at(lst, index, value):
    # new_list=lst[:index]
    new_list = []
    for i in range(index):
        new_list.append(lst[i])
    
    new_list.append(value)
    for i in lst[index:]:
        new_list.append(i)

    return new_list

my_number_list = [1, 2, 3, 4]
value = 5
index = 2
print(insert_at([1, 2, 3, 4], index, value))

# print("highest_score : " , highest_score([17, 19, 20, 16]))


scores = [12, 16, 20]