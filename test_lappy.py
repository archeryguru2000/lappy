"""test_latex_formatter.py
Unit tests for latex_formatter module.
"""

import pytest
from lappy import coef, expn, print_latex, print_exponential, print_w_commas

def test_coef_and_expn():
    assert coef('1.23e+4') == 1.23
    assert expn('1.23e+4') == 4
    assert coef(123.45) == 123.45
    assert expn(123.45) == 0

def test_print_latex_positive():
    result = print_latex(123.45, name='val')
    assert result.startswith('\\def \\val')
    assert '123.5' in result

def test_print_latex_negative():
    result = print_latex(-123.45, name='neg')
    assert '\\negative' in result
    assert '123.5' in result

def test_print_exponential_large():
    result = print_exponential(1.23e8, name='big')
    assert '{\\times}10' in result

def test_print_exponential_negative_exponent():
    result = print_exponential(1.23e-5, name='tiny')
    assert '\\minus' in result

def test_print_w_commas():
    result = print_w_commas(1234567.89, name='big')
    assert '{,}' in result
    assert '1{,}234{,}567.9' in result
