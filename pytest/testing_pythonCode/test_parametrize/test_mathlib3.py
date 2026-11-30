# joel moore                 12/31/2025       test_mathlab3.py

'''
another "parametrize"
'''

import pytest
 
TEST_DATA=[
    (1,11), (2,22), (3,34), (4,44), (5,55)
    ]
@pytest.mark.parametrize("num, result", TEST_DATA)
def test_calculation(num, result):
    assert 11*num == result
    
