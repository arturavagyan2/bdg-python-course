# In text = "ids: AB-12, CD-305; retry 7", use re.search to find the first code and print its full text only if present. Use re.findall to collect all codes. A code has exactly two uppercase ASCII letters, a hyphen and one or more ASCII digits. Then find all runs of decimal digits using \d+. For this text, codes are ["AB-12", "CD-305"] and numeric runs are ["12", "305", "7"]. Here “runs” may be inside a code; no word boundary is required. A text with no code must not crash. Extraction may find a matching fragment in surrounding text; D checks whole inputs.
# Optional: Use \b to restrict a search to word boundaries after comparing a near miss.

import re
text = "ids: AB-12, CD-305; retry 7"
# First code, all codes, numeric runs, then a no-code check.
