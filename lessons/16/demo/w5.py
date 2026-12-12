import re
text = "AB-24 and CD-7"
print(re.findall(r"[A-Z]{2}-[0-9]+", text))
print(re.findall(r"\w+", "file_2 ready"))
print(re.findall(r"\s+", "a  b"))
print(re.findall(r"[0-9]{2,4}", "123"))
print(re.findall(r"ab*c?", "abbb"))
