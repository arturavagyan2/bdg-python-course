raw = "4"
try:
    number = int(raw)
except ValueError:
    print("Not a whole number")
else:
    print(number * 3)
finally:
    print("Attempt finished")
