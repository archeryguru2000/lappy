#!/usr/bin/env python
# -*- coding: utf-8 -*-
#=======================================================================
#  This program is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program.  If not, see <http://www.gnu.org/licenses/>.
#=======================================================================
__author__ = "Chad File"
__author_email__ = "ChadFile@letu.edu"
__date__ = "20 November, 2025"
__url__ = "https://github.com/archeryguru2000/lappy"

"""lappy.py
A Python module for generating LaTeX macro definitions for numeric values
with various formatting options.
"""

from typing import Union
from numpy import float64
import numbers

def coef(n: Union[str, float, int]) -> float:
    """
    Extract the coefficient (mantissa) from a number in scientific notation.

    Args:
        n: A numeric value or string representation (e.g., '1.23e+4').

    Returns:
        float: The mantissa part of the number. If parsing fails, returns float(n).
    """
    try:
        # Convert to string and split on 'e' to isolate the mantissa (left of 'e').
        return float(str(n).split("e")[0])
    except (ValueError, IndexError):
        # Fallback: if not in scientific notation or parsing fails, just cast to float.
        return float(n)

def expn(n: Union[str, float, int]) -> int:
    """
    Extract the exponent from a number in scientific notation.

    Args:
        n: A numeric value or string representation (e.g., '1.23e+4').

    Returns:
        int: The exponent if present; otherwise 0.
    """
    try:
        # Convert to string and split on 'e'; take the exponent part (right of 'e').
        return int(str(n).split("e")[1])
    except (ValueError, IndexError):
        # If no 'e' present or parsing fails, default to 0.
        return 0

def print_latex(prop: Union[numbers.Real, str], name: str = 'prop', prec: str = '0.1f', note: str = '') -> str:
    """
    Generate a LaTeX macro definition for a value with custom formatting.
    Prints a LaTeX macro definition (\\def \\<name>{...}) for a value with custom formatting.

    Behavior:
        - Handles negative values by inserting a `\\negative` macro before the absolute value.
        - Values >= 1e3 are formatted with commas (and commas escaped as '{,}' for LaTeX).
        - Non-numeric values are formatted directly via Python's `format`.
    
    Args:
        prop: Numeric or string value to format.
        name (str): LaTeX macro name (without backslash).
        prec (str): Python format specifier (e.g., '0.1f').
        note (str): Optional comment appended to the LaTeX output.
    
    Output:
        Prints a single line of LaTeX defining \\<name> with formatted content and a trailing `%` comment.

    Returns:
        str: A LaTeX macro definition string.
    
    Examples:
        print_latex(-12.345, name='value', prec='0.2f') ->
            \\def \\value{{{\\negative}12.35}}%  <note>
        print_latex(12345.678, name='big', prec='0.1f') ->
            \\def \\big{12{,}345.7}%  <note>
    """
    # Determine whether `prop` is one of the supported numeric primitive types.
    if isinstance(prop, numbers.Real):
        if prop < 0:
            # For negative values, include a custom LaTeX macro `\negative` before the absolute value.
            # Uses double braces to ensure LaTeX grouping: {{\negative}...}
            return "\\def \\{0}{{{{\\negative}}{1}}}%  {2}".format(name, format(abs(prop), prec), note)
        elif prop >= 1e3:
            # For large values (>= 1000), format with thousands separators, escaping comma for LaTeX.
            return "\\def \\{}{{{}}}%  {}".format(name, format(prop, prec).replace(",", "{,}"), note)
        else:
            # Standard numeric formatting for values < 1000.
            return "\\def \\{}{{{}}}%  {}".format(name, format(prop, prec), note)
    else:
        return "\\def \\{}{{{}}}%  {}".format(name, format(prop, prec), note)

def print_exponential(prop: numbers.Real, name: str = 'prop', prec: str = '0.3e', note: str = '') -> str:
    """
    Generate a LaTeX macro definition for a value in exponential notation.
    Prints a LaTeX macro definition for a value in exponential/scientific notation form when appropriate.

    Strategy:
        - Format `prop` using an exponential specifier (default '0.3e'), then extract:
            C: coefficient/mantissa via `coef(...)`
            E: exponent via `expn(...)`
        - If `prop > 1e7`, print `C × 10^{E}` in LaTeX form.
        - If `E < 0`, print `C × 10^{\\minus E}` (with LaTeX `\\minus` macro for a typographic minus).
        - Otherwise, print only the coefficient C (non-exponential form).
    
    Args:
        prop: Numeric value to format.
        name (str): LaTeX macro name.
        prec (str): Format specifier for exponential notation (e.g., '0.3e').
        note (str): Optional comment.

    Output:
        Prints LaTeX defining \\<name> as either:
            - `C{\\times}10^{E}`
            - `C{\\times}10^{\\minus E}`  (for negative exponents)
            - `C` (coefficient only)        
        
    Returns:
        str: A LaTeX macro definition string.
    """
    # Produce a consistent exponential string (e.g., '1.234e+08') and parse mantissa/exponent.
    formatted = format(prop, prec)
    C = coef(formatted)
    E = expn(formatted)

    if prop > 1e7:
        # Large values: enforce scientific notation `C × 10^{E}`.
        return "\\def \\{}{{{}{{\\times}}10^{{{}}}}}%  {}".format(name, C, E, note)
    elif E < 0:
        # Negative exponents: use LaTeX `\\minus` macro for the minus sign (typographically correct).
        # `abs(E)` used to print the magnitude as a positive number.
        return "\\def \\{}{{{}{{\\times}}10^{{{{\\minus}}{{{}}}}}}}%  {}".format(name, C, abs(E), note)
    else:
        # For moderate values (or small positive exponents), print just the coefficient.
        return "\\def \\{}{{{}}}%  {}".format(name, C, note)


def print_w_commas(num: numbers.Real, name: str = 'prop', prec: str = ',.1f', note: str = '') -> str:
    """
    Generate a LaTeX macro definition for a number with thousands separators.
    Prints a LaTeX macro definition with thousands separators for readability.
    
    Behavior:
        - Formats the number using the comma format (e.g., '12,345.6').
        - Escapes commas as '{,}' to avoid LaTeX interpreting them or spacing issues.
        - Negative values include a `\\negative` macro before the absolute value.
    
    Args:
        num: Numeric value to format.
        name: LaTeX macro name.
        prec: Format specifier with comma grouping (e.g., ',.1f').
        note: Optional comment.

    Output:
        Prints a LaTeX line defining \\<name> with the formatted number and a trailing comment.
    
    Returns:
        str: A LaTeX macro definition string.
    
    Example:
        print_w_commas(1234567.89, name='big', prec=',.2f') ->
            \\def \\big{1{,}234{,}567.89}%  <note>
    """
    formatted = format(abs(num), prec).replace(",", "{,}")
    if num < 0:
        # Negative numbers: prepend the `\\negative` macro and format the absolute value.
        return "\\def \\{}{{{{\\negative}}{}}}%  {}".format(name, formatted, note)
    else:
        # Positive numbers: standard formatting with commas, then escape commas for LaTeX.
        return "\\def \\{}{{{}}}%  {}".format(name, formatted, note)
