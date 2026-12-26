# ## D · Construct from text · 8 min
# 
# Goal: Use cls to preserve the calling class in a factory.
# 
# Complete Reading.from_text(text) as a class method. Input has exactly one colon, in the form "label:integer". Trim both parts, convert the value to int and return cls(label, value). Keep existing constructor validation. Reading.from_text(" A : 7 ") stores "A" and 7; SpecialReading.from_text("B:0") must create a SpecialReading, not a Reading. Negative or nonnumeric values raise ValueError. No custom parser is needed.
# 
# Optional extra: Check inputs with no colon or two colons; describe the ValueError from unpacking.

class Reading:
    def __init__(self, label, value):
        if value < 0:
            raise ValueError("negative reading")
        self.label = label
        self.value = value
    @classmethod
    def from_text(cls, text):
        pass

class SpecialReading(Reading):
    pass

# Check both calling classes, not only field values.
