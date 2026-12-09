# Work in `practice-project/test_calculator.py`. Import divide from calculator. Write named tests for 12 / 3, 0 / 5 and division by zero. The first two return numbers; division by zero must raise ZeroDivisionError. Run `python -m pytest test_calculator.py -q`. Read a failure if you get one: do not change the correct divide function to hide it. Use no input() in tests.
# Optional: Add one negative-number case and explain its expected sign.

from calculator import divide
import pytest

# Write test_* functions with assert and a specific pytest.raises block.
