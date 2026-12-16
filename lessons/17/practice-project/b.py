# B · Parse and validate one contact
# **Goal:** Implement the first part of the feature using your checks.
# Complete normalize_phone and parse_contact. Use the supplied compact_phone helper only after checking allowed characters. Apply the rule order from the contract. Return a new dictionary for a valid record; raise a specific ValueError reason otherwise. Do not print, read input or handle duplicates here.
# Example: `parse_contact("  Nora   Ali |098-234-567")` returns `{"name": "Nora Ali", "phone": "098234567"}`. `parse_contact("Nora|098x234567")` raises ValueError with `phone characters`.
# Work independently for the first six minutes, then inspect P2 if helpful. Adapt only what survives your own checks. Run your successful case and one exact-reason error check. Record one accepted hint or corrected proposal.
# **Optional extra:** Compare eight, nine and ten digits; include a phone containing a tab.

from importer import normalize_phone, parse_contact

# Edit importer.py; add checks to check_importer.py. This import alone is not a check.
