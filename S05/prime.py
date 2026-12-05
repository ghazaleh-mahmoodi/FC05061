def is_prime(n):
    for i in range(2, n):
        if n%i==0:
            print(n%i)
            return False
        
    return True

def count_mazrab(n):
    sum = 0
    for i in range(2, n):
        if n%i==0:
            sum=sum+1
    return sum

def count_prime_range(start, end):

    count=0
    for n in range(start, end+1):
        if count_mazrab(n)==0:
            count+=1
    return count

s = 1
e = 100
count_prime = count_prime_range(s, e)
print(count_prime)