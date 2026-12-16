# E · Verify, refactor and use the feature
# **Goal:** Leave with a working feature and evidence for a small refactor.
# Spend the first ten minutes finishing your importer and converting your independent cases into executable checks. Cover a normal batch, malformed separator(s), blank name, forbidden phone character, eight/nine/ten digits, formatted duplicates, empty input, output order, original positions and unchanged input. Several rules can share one small batch. Ask for additional ideas with P5 only after choosing your own cases. Work out expectations yourself.
# Freeze a few complete reports, then use P4 to request a helper for repeated rejection dictionaries. Inspect/adapt the suggestion. Run the same checks before and after and inspect your diff. Retain exactly the public contract.
# Finally, pass accepted contacts to the supplied Lesson 15 find_contact function. For the worked batch, an exact lookup of "Mina" must return her normalized contact. This proves the feature fits the existing dictionary shape. Use main.py in the script route, or import/copy the public find_contact function in your notebook.
# Save your code and checks. Commit locally and push through Git when ready. Write two short notes: one accepted suggestion with evidence, and one rejected/corrected suggestion with a counterexample. State one remaining limit. No new homework is assigned.
# **Optional extra:** Check that changing an output dictionary does not affect a later call.
# 
# ### Optional stretch · Merge with existing contacts
# Only after the required feature works. Write merge_contacts(existing, raw_contacts), returning (merged, rejected). Existing contacts are already valid/normalized and have unique phones. Copy their dictionaries, preserve their order, and let them take priority over incoming records with the same phone. Append new accepted contacts in encounter order. Keep both inputs unchanged; rejection positions refer only to incoming lines. Example: existing `[{"name":"Nora", "phone":"098234567"}]` plus `["Other|098-234-567", "Tara|097123456"]` retains Nora, adds Tara, and rejects incoming line 1 as `duplicate phone`. No files or UI are required. Estimated additional 15–20 minutes; outside the core class workload.

# This filename is retained for old links. The activity is now contact importing.
# Edit importer.py, run check_importer.py and main.py; no stock-allocation task remains.
