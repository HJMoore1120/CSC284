# joel moore   12/31/2025   test_function01.py

'''
testing multiple functions with pytest
www.softwaretestinghelp.com

'''

import mathlib

 # =============== Verify the output of `calc_addition` function
def test_calc_addition():
    output = mathlib.calc_addition(2,4)
    assert output == 6

 #=====================“””Verify the output of `calc_substraction` function”””
def test_calc_substraction():
    output = mathlib.calc_substraction(2, 4)
    assert output == -2

# ======================= “””Verify the output of `calc_multiply` function”””
def test_calc_multiply():
    output = mathlib.calc_multiply(2,4)
    assert output == 8

    
