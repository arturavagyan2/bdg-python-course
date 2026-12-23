# ## B · Repair child initialization · 10 min
# 
# Goal: Forward actual arguments to shared initialization.
# 
# Member rejects negative credits. PremiumMember currently loses the supplied name and credits. Repair only its initializer so it reuses Member initialization and stores bonus. PremiumMember("Ani", 4, 2) must keep name "Ani", credits 4 and bonus 2. Negative credits must still raise ValueError. Check two different names, not just one.
# 
# Optional extra: Add an inherited display method to Member and call it through both kinds of object.

class Member:
    def __init__(self, name, credits):
        if credits < 0:
            raise ValueError("negative credits")
        self.name = name
        self.credits = credits

class PremiumMember(Member):
    def __init__(self, name, credits, bonus):
        super().__init__("Guest", 0)
        self.bonus = bonus

# Create objects and check the original inputs survive.
