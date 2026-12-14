import pytest
import S13

@pytest.mark.skip("Not Implemented")
def test_gcd():
    assert S13.gcd(12, 18) == 6
    assert S13.gcd(12, 4)  == 4
    assert S13.gcd(17, 19) == 1

@pytest.mark.skip("Not Implemented")
def test_reverse_list():
    
    assert S13.reverse_list([1, 2, 3, 4]) == [4, 3, 2, 1]
    assert S13.reverse_list([1, 2, 3, 4, 5]) == [5, 4, 3, 2, 1]
    assert S13.reverse_list( [1]) == [1]
    assert S13.reverse_list([1, 2, 2, 3]) == [3, 2, 2, 1]

@pytest.mark.skip("Not Implemented")
def test_reverse_list_v2():
    
    assert S13.reverse_list_v2([1, 2, 3, 4]) == [4, 3, 2, 1]
    assert S13.reverse_list_v2([1, 2, 3, 4, 5]) == [5, 4, 3, 2, 1]
    assert S13.reverse_list_v2( [1]) == [1]
    assert S13.reverse_list_v2([1, 2, 2, 3]) == [3, 2, 2, 1]

@pytest.mark.skip("Not Implemented")
def test_is_prime():
    assert S13.is_prime(0) == False
    assert S13.is_prime(1) == False
    assert S13.is_prime(2) == True
    assert S13.is_prime(3) == True
    assert S13.is_prime(4) == False
    assert S13.is_prime(9) == False
    assert S13.is_prime(17) == True
    assert S13.is_prime(-5) == False

@pytest.mark.skip("Not Implemented")
def test_sum_at_prime_indices():
    assert S13.sum_at_prime_indices([1, 2, 3, 4, 5, 6, 7, 8]) == 21
    assert S13.sum_at_prime_indices([10, 20, 30, 40]) == 70
    assert S13.sum_at_prime_indices([1, 2, 3]) == 3
    assert S13.sum_at_prime_indices([1, 2]) == 0
    assert S13.sum_at_prime_indices([1]) == 0
    assert S13.sum_at_prime_indices([]) == 0
    assert S13.sum_at_prime_indices([0, 0, -3, -4]) == -7
    

