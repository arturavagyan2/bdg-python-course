# A · Plan responsibilities and checks
# **Goal:** Decide which function owns each rule and choose independent evidence.
# Before inspecting importer.py, propose a small function breakdown in your own words. Compare it with the supplied boundaries: phone normalization, one-record parsing, whole-batch importing. Which function should know about duplicates, and why?
# Write at least three concrete cases with expected results: one successful parse, one rejected record and one batch that continues after a rejection. Choose at least one input different from the worked batch. Draft assertions or a named check function, but do not claim they passed before the implementation exists. Include one expected ValueError reason.
# Write a bounded request for the part you find uncertain, using P2/P3 as a format. Do not request the whole application.
# **Optional extra:** Choose a case where the order of validation rules determines the reason.

# Plan: function -> responsibility -> input/output.
# Write independent inputs, expected results and reasons first.
def check_my_importer():
    # Add assertions here, then call this function after B/C are implemented.
    pass
