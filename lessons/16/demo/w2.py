raw = "  backup-file   READY  "
parts = raw.strip().lower().replace("-", "_").split()
clean = " | ".join(parts)
print(clean)
print(clean[:6])
print(clean[-1])
