# Contact import contract

Build `import_contacts(raw_contacts)` as an in-memory feature for the contact book. Input is a list of strings, one record per string. All examples are synthetic. This is a simplified classroom phone rule, not real-world phone validation. No files, accounts or packages are needed.

## Record rules, in this order
1. A record must contain **exactly one literal `|`**. Missing or extra separators reject the record with `separator`. Blank lines count as records and fail this rule. Do not skip them before numbering.
2. Clean the name with `" ".join(name.split())`: remove outer whitespace and collapse internal whitespace. Preserve case and punctuation. A name with no characters after cleanup rejects with `empty name`. No other name rule applies.
3. The phone field may contain only ASCII digits `0`–`9`, the ordinary ASCII space, and `-`. Tabs, newlines, letters, `+`, parentheses and non-ASCII digits reject with `phone characters`. Check allowed characters **before** removing spaces/hyphens. Do not strip the whole record first.
4. Remove ordinary spaces and hyphens from the phone. The result must contain **exactly nine digits**, including any leading zero. Otherwise reject with `phone length`. A missing phone is a length failure.
5. Compare the normalized phone against phones of **previously accepted** records in this batch. Keep the first valid record; reject every later occurrence with `duplicate phone`, even if its name differs. An invalid record never reserves a phone. Different phones may share a name. Each call starts with an empty duplicate set.

When a record violates several rules, report only the first applicable reason above. Continue with the next record after a rejection. Do not sort either output.

## Function boundaries
- `compact_phone(phone)` is supplied: removes ASCII spaces/hyphens only. It does **not** validate.
- `normalize_phone(phone)` returns nine-digit text, or raises `ValueError("phone characters")` / `ValueError("phone length")`.
- `parse_contact(line)` returns a **new** `{"name": cleaned_name, "phone": normalized_phone}` dictionary, or raises `ValueError` with one of the first four reasons. It handles one record and knows nothing about duplicates.
- `import_contacts(raw_contacts)` returns `(accepted, rejected)`, a tuple of two lists. Catch `ValueError` from parsing **inside the loop**. Accepted entries have exactly `name` and `phone`. Rejected entries have exactly `line`, `raw`, `reason`, where `line` is the original 1-based position, `raw` is the original string unchanged, and `reason` is the exact reason text above. Each input record belongs to exactly one output list.
- Do not modify `raw_contacts`. Return fresh lists/dictionaries on each call. Empty input returns `([], [])`. Rejections are normal import results, not reasons to stop the batch.

## Worked batch
```python
raw_contacts = [
    " Mina | 091-123-456 ",
    "OMAR|099 222 333",
    "mina|091123456",
    "Lilit|",
    "invalid record",
]
```
Expected accepted:
```python
[{"name": "Mina", "phone": "091123456"},
 {"name": "OMAR", "phone": "099222333"}]
```
Expected rejected:
```python
[{"line": 3, "raw": "mina|091123456", "reason": "duplicate phone"},
 {"line": 4, "raw": "Lilit|", "reason": "phone length"},
 {"line": 5, "raw": "invalid record", "reason": "separator"}]
```
These are acceptance examples, not an implementation. Choose additional examples independently. A passing example or AI-generated test list does not prove every rule.

## Link to the existing contact book
Accepted dictionaries use the same name/phone shape as Lesson 15's `contacts.py` (copied unchanged into practice-project). Pass the accepted list to `find_contact`. Its lookup is exact and case-sensitive: importing does not silently change that rule. Importing creates a batch result; merging into an existing list is the separate optional stretch.
