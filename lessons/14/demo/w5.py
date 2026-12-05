def double_count(count):
    if count < 0:
        raise ValueError("Count must not be negative")
    return count * 2

print(double_count(3))
