# ## A · Locate and repair six errors · 15 min
# **Goal:** Identify the failing operation and make a small appropriate repair.

# Use the six short snippets below (A1–A6). Predict the error type, then run one at a time in your own scratch cell; A1 has invalid syntax. For each record the type, failing operation and smallest sensible repair. A2 should calculate 7; A3 should convert a numeric text to 7; A4 should display the existing name; A5 should display the last item; A6 should report False for an absent path without reading a file. Rerun your repairs. Do not hide them behind except.

# **Check:** Repaired outputs: Ready, 7, 7, Sam, 7, False. Path.exists() returns a Boolean for existence; it does not read contents.

# **Extra (optional):** Explain why a wrong numeric answer may have no traceback.
# A1: if True  (missing colon)
#         print("Ready")
# A2: print("5" + 2)
# A3: print(int("seven"))
# A4: person = {"name": "Sam"}; print(person["phone"])
# A5: values = [2, 7]; print(values[2])
# A6: from pathlib import Path; Path("bdg_intentionally_absent_A.data").stat()
# Put each repaired snippet and your diagnosis below.
