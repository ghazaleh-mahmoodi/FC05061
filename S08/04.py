def mysum(nums):
    sum = 0
    for w in nums:
        sum = sum + w
    return sum

def getmin(nums):
    return 0

def getmax(nums):
    return 0

def getmul(nums):
    return 1


myn = [1, 5 ,7] 
print(mysum(w)) # 13

myn.append(10)
print(mysum(myn)) # 23
