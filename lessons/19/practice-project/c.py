# ## C · Extend a returned result · 10 min
# 
# Goal: Override an operation while reusing the parent method.
# 
# Message.text returns its stored body. Implement TaggedMessage(body, tag) and override text. TaggedMessage("Saved", "INFO").text() must return "[INFO] Saved" by using super().text(). Repeated calls must not change body or add more prefixes. Plain Message behavior must stay unchanged.
# 
# Optional extra: Use __str__ to call text(), then compare str(m) with m.text().

class Message:
    def __init__(self, body):
        self.body = body
    def text(self):
        return self.body

class TaggedMessage(Message):
    def __init__(self, body, tag):
        pass
    def text(self):
        pass

# Check a plain message and two repeated tagged calls.
