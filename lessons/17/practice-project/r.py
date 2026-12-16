# R · Predict the import report
# **Goal:** Interpret the contract before asking for code.
# Read the record rules in the contract above. Without running code or opening an AI chat, predict the accepted names/phones and the rejected original line numbers/reasons for the worked batch. Add one question about a rule that could be misunderstood. Explain why the third record does not replace the first.
# **Check:** Account for all five records. Compare with the contract's worked report after your prediction.
# **Optional extra:** Predict a blank first line followed by one valid record.

raw_contacts = [
    " Mina | 091-123-456 ", "OMAR|099 222 333", "mina|091123456",
    "Lilit|", "invalid record",
]
# Write predictions in a Markdown cell before comparing the worked report.
