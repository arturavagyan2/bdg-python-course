import re
from importer import parse_contact

def proposed_phone(phone):
    # Synthetic proposal, deliberately unverified.
    digits = "".join(re.findall(r"[0-9]", phone))
    if len(digits) != 9:
        raise ValueError("phone length")
    return digits

def proposed_import(raw_contacts):
    # Synthetic proposal, deliberately flawed. Inspect after your C attempt.
    accepted = []
    rejected = []
    seen = set()
    for line_number, line in enumerate(raw_contacts, start=1):
        try:
            contact = parse_contact(line)
        except ValueError as error:
            rejected.append({"line": line_number, "raw": line, "reason": str(error)})
            return accepted, rejected
        if contact["phone"] in seen:
            rejected.append({"line": line_number, "raw": line, "reason": "duplicate phone"})
        else:
            seen.add(line)
            accepted.append(contact)
    return accepted, rejected
