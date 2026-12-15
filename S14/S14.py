StudentList = [
    {"Name": "Zahra", "Age": 18, "Scores": [15, 19, 17]},
    {"Name": "Fateme", "Age": 19, "Scores": [18, 20, 16]},
    {"Name": "Ali", "Age": 17, "Scores": [13, 15, 14]},
    {"Name": "Zoha", "Age": 21, "Scores": [19, 20, 18]},
    {"Name": "Mahdi", "Age": 16, "Scores": [14, 16, 15]},
    {"Name": "Elnaz", "Age": 17, "Scores": [20, 19, 20]},
    {"Name": "Melika", "Age": 22, "Scores": [12, 14, 13]},
    {"Name": "Hoda", "Age": 16, "Scores": [18, 19, 20]},
    {"Name": "Mohsen", "Age": 20, "Scores": [15, 16, 17]},
    {"Name": "Saman", "Age": 22, "Scores": [18, 19, 20]},
    {"Name": "Hosna", "Age": 23, "Scores": [10, 11, 12]},
]


# Q1. Calculate each student's average (Scores).
# Store the rounded average (2 decimal places) in a new key, "Avg",
# in each student's dictionary. Return the updated list.
def caculate_avg(nums):
    sum = 0
    for s in nums:
        sum+=s
    return round(sum/len(nums), 2)

def student_avg(students):

    for st in students:
        # print(type(st))
        # sum = 0
        # for s in st['Scores']:
        #     sum+=s
        # st['Avg'] = round(sum/len(st['Scores']), 2)

        #append
        st['Avg'] = caculate_avg(st['Scores'])

    return students

print(student_avg(StudentList))

# Q2. Calculate the average age of all students.
# Round to 2 decimal places. Return 0 for an empty list.
def avg_age(students):
    if len(students) == 0:
        return 0
    
    sum = 0
    for s in students:
        sum+= s['Age']

    return round(sum/len(students), 2)


# Q3. Return the name of the student with the highest average score.
# Use the "Avg" key calculated in Q1.
# If there is a tie, return the first student's name.
# Return None for an empty list.
def top_student(students):
    pass



Products = {
    "Laptop": {"Price": 500, "Count": 3},
    "Mouse": {"Price": 20, "Count": 10},
    "Keyboard": {"Price": 50, "Count": 5},
    "Monitor": {"Price": 200, "Count": 2},
    "Headset": {"Price": 40, "Count": 0},
}


# Q4. Return the total inventory value (Price * Count for each product).
# Return 0 for an empty dictionary.
def total_value(products):
    pass

# Q5. Return a list of product names whose Count is less than n.
# Preserve the original dictionary order.
def low_stock(products, n):
    pass
