import pytest

def get_min(a, b):
    min = 0
    if a > b:
        min=b

    else:
        min=a

    return min

def gcd(a, b):
    result = 1
    for i in range(get_min(a, b), 0, -1):
        if a%i == 0 and b%i == 0:
            result = i
            break
    return result

def reverse_list(lst):
    pass

def reverse_list_v2(lst):
    pass

def sum_at_prime_indices(lst):
    pass

def is_prime(n):
    pass


