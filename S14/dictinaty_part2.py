student_list = [{"name":"Zahra", "Age":18, "Avg":15.98},
                {"name":"Fateme", "Age":19, "Avg":18.08},
                {"name":"Ali", "Age":17, "Avg":13.15},
                {"name":"Zoha", "Age":21, "Avg":19.12},
                {"name":"Mahdi", "Age":16, "Avg":14.81},
                {"name":"Elnaz", "Age":17, "Avg":19.98},
                {"name":"Melika", "Age":22, "Avg":12.76},
                {"name":"Hoda", "Age":16, "Avg":18.89},
                {"name":"Mohsen", "Age":20, "Avg":15.56},
                {"name":"Saman", "Age":22, "Avg":18.63},
                {"name":"Hosna", "Age":23, "Avg":10.18},]

for student in student_list:
    print(student)

print(type(student_list))
print("----------")
for s in student_list:
    print(type(s))
    print(s['name'])

def item_count(lst):
    pass