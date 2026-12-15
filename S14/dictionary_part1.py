names = ["Ali", "Fatemeh", "Zahra", 'Sara']
score = [20   , 19,     18,       17]


student_score = {'Ali' : 20,
                 'Fatemeh' : 19,
                 'Zahra' : 18,
                 'Sara' : 17}

print(student_score.get('sssdds'))
# print(student_score['sssdds'])
print(student_score.get('Ali'))

# student_score_v2 = dict(Ali = 20, Faatemh = 19, Zahra = 18)
# print(type(student_score_v2))
# print(student_score_v2)


# student_score_v3 = dict(Ali = 20)
# for i in range(len(names)):
#     student_score_v3[names[i]] = score[i]

# for n, s in zip(names, score):
#     print(f" {n} : {s}")
#     student_score_v3[n] = s

# print(f"student_score_v3 : {student_score_v3}")

# student_score_v4 = dict(zip(names, score))

# print(f"student_score_v4 : {student_score_v4}")

# #show key
# print(student_score['ssss'])
# print(student_score.get('Fatemeh'))

# #append
# student_score['Reza'] = 18
# print(student_score)

# # #Edit
# student_score['Ali'] = 10
# print(student_score)

# print(student_score.keys())
# print(student_score.values())

# del student_score['Sara']
# print(student_score)

# #key
# for name in student_score.keys():
#     print(name)
#     print(student_score[name])
#     print(student_score.get(name))

# print()
# #value
# for score in student_score.values():
#     print(score)

# #key, value
# for key, value in student_score.items():
#     print(f"{key} : {value}")

