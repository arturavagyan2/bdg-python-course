raw = "six"
try:
    number = int(raw)
    print("Converted", number)
except ValueError:
    print("Enter a whole number")
