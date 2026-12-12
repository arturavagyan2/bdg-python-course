import re
email_pattern = r"[A-Za-z0-9_.+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}"
phone_pattern = r"[0-9]{3}-[0-9]{6}"
print(re.fullmatch(email_pattern, "sam+2@example.org") is not None)
print(re.fullmatch(email_pattern, "sam@example") is not None)
print(re.fullmatch(phone_pattern, "010-123456") is not None)
print(re.fullmatch(phone_pattern, "x010-123456") is not None)
