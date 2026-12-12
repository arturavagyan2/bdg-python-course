import re
pattern = r"([A-Z]{2})-([0-9]{2})"
match = re.search(pattern, "ID AB-24")
if match is not None:
    print(match.group(1), match.group(2))
print(re.findall(pattern, "AB-24 CD-70"))
print(re.fullmatch(pattern, "xAB-24x") is not None)
