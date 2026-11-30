# joel moore                       12/31/2025        test_mathlib2.py

'''
another "parametrize" test
'''


import pytest
import mathlib

TEST_DATA = [
     (5,25), (6,36),(7,50),(-4,19)
     ]
@pytest.mark.parametrize("test_input, expected_output", TEST_DATA )

def test_cal_square(test_input, expected_output):
        result = mathlib.cal_square(test_input)
        assert result == expected_output

 
