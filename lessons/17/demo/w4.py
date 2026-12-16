def compact_phone(phone):
    return phone.replace(" ", "").replace("-", "")

seen = {"098234567"}
for phone in ["098-234-567", "098 234 567", "097123456"]:
    key = compact_phone(phone)
    print(key, key in seen)
