import pytest
import S10

def test_add():
    assert S10.add(2, 3) == 5
    assert S10.add(7, 0) == 7
    assert S10.add(-4, 6) == 2