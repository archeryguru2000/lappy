[![Python CI](https://github.com/archeryguru2000/lappy/actions/workflows/python-ci.yml/badge.svg)](https://github.com/archeryguru2000/lappy/actions/workflows/python-ci.yml)
[![Python Versions](https://img.shields.io/badge/python-3.8%20|%203.9%20|%203.10%20|%203.11-blue.svg)](https://www.python.org/)
[![PyPI version](https://badge.fury.io/py/lappy.svg)](https://badge.fury.io/py/lappy)
[![Documentation Status](https://readthedocs.org/projects/lappy/badge/?version=latest)](https://lappy.readthedocs.io/en/latest/?badge=latest)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![](https://img.shields.io/static/v1?label=Github%20Sponsor&message=%E2%9D%A4&logo=GitHub&color=%23fe8e86)](https://github.com/sponsors/archeryguru)

# LaTeX Printing for Python

lappy is a **LA**TeX **P**rinting module for **PY**thon that generates LaTeX macro definitions for numeric values with various formatting options.

## Features
- Format numbers for LaTeX macros with custom precision.
- Handle negative numbers with `\negative` macro.
- Support scientific notation (`C \times 10^{E}`) for large or small values.
- Insert thousands separators for readability.

## Installation

Clone the repository and install using `pip`:

```bash
pip install .
```

This uses the `pyproject.toml` file for modern packaging.

## Usage Examples

```python
from lappy import print_latex, print_exponential, print_w_commas

# Basic LaTeX formatting
print(print_latex(-123.45, name='val'))
# Output: \def \val{{{\negative}123.5}}%  

# Exponential formatting
print(print_exponential(1.23e-5, name='tiny'))
# Output: \def \tiny{1.23{\times}10^{{\minus}{5}}}%  

# Thousands separators
print(print_w_commas(1234567.89, name='big'))
# Output: \def \big{1{,}234{,}567.9}%  
```

## Running Tests

We use `pytest` for testing. To run tests:

```bash
pytest
```

Or inside the provided Jupyter notebook:

```bash
!pytest --maxfail=1 --disable-warnings -q
```

## Project Structure
```
lappy.py                 # Main module
pyproject.toml           # Packaging configuration
test_lappy.py            # Unit tests
example_usage.ipynb      # Jupyter notebook demo
README.md                # This file
```

## Requirements
- Python >= 3.8
- numpy >= 1.21
- pytest >= 6.0 (for testing)

## License
GNU General Public License v3.0
