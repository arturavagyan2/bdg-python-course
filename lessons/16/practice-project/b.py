# Write format_rows(rows), returning one string per (code, label, amount) tuple. Show code padded to three digits, label left-aligned to a minimum width of 10, and amount right-aligned to width 7 with two decimals. Separate fields with " | ". For (7, "CPU", 12.5), expect "007 | CPU        |   12.50". Use f-strings; do not change the stored numbers. Empty rows return []. Write the same single example once with .format to compare syntax. Padding is a minimum width, not truncation.
# Optional: Check zero, a negative amount and a long label; explain alignment without changing the values.

def format_rows(rows):
    return []

# Compare one equivalent .format expression after implementing the rows.
