# joel moore              12/31/2025                 testrough1.py

'''
pytest with fixtures
www.softwaretestinghelp.com

'''

# ================= In the “testrough1.py” file insert
 

import pytest
 
def test_total_divisible_by_5(input_total):
    assert input_total % 5 == 0
 
 
def test_total_divisible_by_10(input_total):
    assert input_total % 10 == 0
 
 
def test_total_divisible_by_20(input_total):
    assert input_total % 20 == 0
 
 
def test_total_divisible_by_9(input_total):
    assert input_total % 9 == 0
    
