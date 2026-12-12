# Complete text_counts(text) and scan_text(text) in the notebook or `practice-project/text_tool.py`. Use the supplied show_report unchanged.
# 
# text_counts returns a dictionary with characters, words and sentences. Characters count len of the original text, including whitespace. Words are whitespace-separated pieces from split(). For this simple analyzer, sentences are nonempty pieces after splitting on . ! or ?; count trailing text without punctuation too, and ignore empty pieces from repeated punctuation. Replace ! and ? with . before splitting. These are explicit approximations, not linguistic analysis.
# 
# scan_text returns lists under emails, numbers and codes. Use the W7 email-like pattern for extraction, \d+ for digit runs, and r"([A-Z]{2})-([0-9]{3})" for code groups. Preserve duplicates and order. Code matches become (letters, number_text) tuples; here the zeros stay because this is extraction, not parse_code. Extraction finds matching fragments; do not treat them as validated whole inputs.
# 
# For "Hi! AB-007 has 2 files. Email a@example.org", counts are {"characters": 43, "words": 7, "sentences": 4}. The dot inside the address is counted as a separator by our deliberately simple rule. Extract emails ["a@example.org"], numbers ["007", "2"], codes [("AB", "007")]. Also check empty text and repeated punctuation. Save the script, run it and make a local commit/push. Work in memory; file reading comes later.
# Optional: Write pytest checks for empty text and repeated punctuation in your own copy; preserve today’s contract.

import re

def text_counts(text):
    return {}

def scan_text(text):
    return {}

def show_report(counts, found):
    for label, value in counts.items():
        print(f"{label:<10}: {value:03}")
    for label, values in found.items():
        print(f"{label:<10}: {values}")

# After implementing, call show_report(text_counts(text), scan_text(text)).
