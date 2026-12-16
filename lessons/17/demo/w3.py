import re

def proposed_phone(phone):
    digits = "".join(re.findall(r"[0-9]", phone))
    if len(digits) != 9:
        raise ValueError("phone length")
    return digits

print(proposed_phone("098-234-567"))
print(proposed_phone("098x234567"))
