def compact_phone(phone):
    """Remove formatting only. The caller must validate allowed characters."""
    return phone.replace(" ", "").replace("-", "")

def normalize_phone(phone):
    # B: reject forbidden characters, then enforce the nine-digit rule.
    pass

def parse_contact(line):
    # B: enforce separator/name rules; call normalize_phone.
    pass

def import_contacts(raw_contacts):
    # C: allocate fresh outputs and duplicate tracking for this call.
    # For each original line: parse, record a rejection or accept once.
    return [], []
