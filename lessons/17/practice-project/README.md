# Lesson 17 · Contact import project
Copy the whole lessons/17 folder into your own classwork repository so contract.md and ai-responses.md remain beside practice-project/. Read [the contract](../contract.md) and keep [the prepared interactions](../ai-responses.md) available offline for P1–P5. All inputs are synthetic in-memory strings.

Work in importer.py and check_importer.py. importer.py supplies compact_phone only: complete normalize_phone, parse_contact and import_contacts. contacts.py is unchanged Lesson 15 code. main.py demonstrates the existing contact-book integration after your implementation works. candidates.py contains labelled flawed proposals, not solutions; open it only at the requested stage.

R: predict the contract report. A: plan functions and independent checks. B: implement one-record rules. C: implement the batch. D: inspect/repair the candidate in scratch. E: finish checks, refactor and integrate. r.py/a.py/b.py/c.py/d.py/allocation.py retain the activity entry points; allocation.py is now an E guide, not an allocation program. Full instructions are in the matching notebook headings. Choose this route OR the notebook, not both.

From your copied folder with the intended Python 3.12+ interpreter:
```bash
python check_importer.py
python main.py
```
The initial check file has no assertions. An exit code of zero before adding/running checks is not completion. Use plain asserts and specific try/except ValueError checks; existing pytest is optional. If using pytest, save real test_*.py files and run python -m pytest -q in the Lesson 15 environment. Do not install a new dependency for this workshop.

After writing checks, save a baseline commit before the E refactor if possible. Inspect changes with git diff -- importer.py, run the same checks, then commit locally and push. If authentication is blocked, preserve the local commit and arrange help later. Do not substitute website uploads. No new homework or deadline is created.
