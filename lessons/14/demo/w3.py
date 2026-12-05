raw = "0"
try:
    print(12 / float(raw))
except ValueError:
    print("Enter a number")
except ZeroDivisionError:
    print("Use a non-zero divisor")
