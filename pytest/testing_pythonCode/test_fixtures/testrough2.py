# joel moore                12/31/2025            testrough2.py

'''
testing with fixtures
www.softwaretestinghelp.com

'''

# ==================== In the “testrough2.py” file insert
 
import pytest

 
def test_total_divisible_by_6(input_total):
    assert input_total % 6 == 0
 
 
def test_total_divisible_by_15(input_total):
    assert input_total % 15 == 0
 
 
def test_total_divisible_by_9(input_total):
    assert input_total % 9  == 0
