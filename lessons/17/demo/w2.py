for line in ["Nora|098123456", "invalid record", "Nora|098123456|extra"]:
    fields = line.split("|")
    print(len(fields), fields)
