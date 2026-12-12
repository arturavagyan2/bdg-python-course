import re
text = "queue 12, retry 3"
match = re.search(r"\d+", text)
if match is not None:
    print(match.group(0))
print(re.findall(r"\d+", text))
