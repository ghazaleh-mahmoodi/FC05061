def reverse_list(lst):
    nums = []

    # for i in range(1, len(lst)+1, 1):
    #         nums.append(lst[-i])

    for i in range(len(lst)-1, -1, -1):
        nums.append(lst[i])

    # i = len(lst) - 1
    # while i != -1:
    #     nums.append(lst[i])
    #     i= i -1

    return nums

def reverse_list_v2(lst):
    
    n = len(lst)-1
    for i in range(len(lst)//2):
        temp = lst[i]
        lst[i] = lst[n-i]
        lst[n-i] = temp

        # lst[i], lst[n-i] = lst[n-i], lst[i]
    
    # for i in range(len(lst)-1, -1, -1):
    #     lst.append(lst[i])
    #     lst.pop(i)
    
    return lst

def sum_at_prime_indices(lst):
    total = 0
    
    for i in range(len(lst)):
        if is_prime(i):
            total = total + lst[i]

    return total

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n%i == 0:
            return False
    
    return True


print(sum_at_prime_indices([1, 2, 6, 6, 7]))
print(sum_at_prime_indices([1, 2, 6, 6, 7]))



