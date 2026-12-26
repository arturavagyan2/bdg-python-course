# ## R · Choose the method that runs · 5 min
# 
# Goal: Retrieve overriding and inherited initialization.
# 
# Predict the two printed lines before running. Then modify TaggedLabel.text to reuse the parent result with super().text() instead of returning the fixed word. With caption "Ready", expect "TAG: Ready"; with "Waiting", expect "TAG: Waiting". Keep the base class unchanged.
# 
# Optional extra: Change the caption on one object and call text again.

class Label:
    def __init__(self, caption):
        self.caption = caption
    def text(self):
        return self.caption

class TaggedLabel(Label):
    def text(self):
        return "TAG"

print(Label("Ready").text())
print(TaggedLabel("Ready").text())
