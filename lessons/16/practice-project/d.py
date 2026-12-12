# Write parse_code(text). A valid value is exactly two uppercase ASCII letters, a hyphen, and exactly three ASCII digits. Return (letters, integer_number) when valid and None otherwise. Use two capturing groups with fullmatch. "AB-007" returns ("AB", 7); "xAB-007", "AB-07", "ab-007" and "AB-007x" return None. Preserve the strict input rule: do not strip text here. Then use the supplied W7 patterns to classify an email-like value and a phone value; explain why neither proves a real account exists.
# Optional: Test a trailing newline and explain the strict full-input result.

import re

def parse_code(text):
    return None

# Compare W7 email-like and phone fullmatch results in scratch checks.
