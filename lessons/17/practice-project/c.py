# C · Import the whole batch
# **Goal:** Combine parsing, rejection reporting and duplicate detection.
# Complete import_contacts using your B functions. Use enumerate(..., start=1) on the original list. Catch parsing ValueError inside the loop, record its message and continue. Duplicate checks concern normalized phones of accepted records, not raw lines or names. Keep output order and return both lists. Re-read the contract's exact dictionary shapes.
# Check your A continuation case, a formatted duplicate and empty input. Check the original input is unchanged. Write code independently before viewing P3. In notebooks, leave P3 closed until D.
# **Optional extra:** Repeat the call on the same input. It must produce equal results without retaining earlier duplicate state.

from importer import import_contacts

# Edit importer.py; add checks to check_importer.py. This import alone is not a check.
