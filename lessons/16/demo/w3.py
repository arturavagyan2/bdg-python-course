name = "Scan"
cost = 2.5
print(name.startswith("Sc"), name.endswith("an"))
print(name.find("Sc"), name.find("x"))
print(f"{name:<8}|{7:>3}|{cost:.2f}|{7:03}")
print("{}: {:.2f}".format(name, cost))
