# Prepared AI interactions

All responses below are **synthetic teaching examples**, authored locally. They are not observed vendor outputs. Some code is deliberately flawed. Try the task first, inspect code before running, and compare it with your independently chosen expectations. No account or internet is required. Copilot, Cursor and Claude are examples of assistants; no vendor installation or feature is required.

## How to use the offline route

Write the same request in a Markdown cell or comment. Read the matching prepared response at the scheduled stage. Run the same checks and explain the same decisions as the live route. A detailed prompt does not guarantee correctness. AI-generated tests are suggestions, not independent proof. Use only synthetic records; omit tokens, real contacts and private course files. Never run generated commands or install packages automatically.

## P1 · Explain the traceback

**Example prompt**
```text
I am adding in-memory contact importing to a Python contact book. Records must contain exactly one |. This code fails for line = "Nora|098123456|extra":
name, phone = line.split("|")
ValueError: too many values to unpack (expected 2)
Explain the failed operation and give one hint for checking the separator rule before unpacking. Do not rewrite the importer or suggest dependencies. We know lists, loops, functions, specific exceptions and string methods.
```

**Follow-up prompt**
```text
Your explanation mentions malformed input. For a line with no separator and one with two separators, how many pieces does split return? Keep the exact-one-separator rule.
```

**Prepared response, explanation to evaluate:**
`split("|")` makes three pieces here, while unpacking expects two. Inspect the number of pieces before unpacking. A line with no separator makes one piece. Preserve the rule requiring exactly two pieces, rather than discarding extras.

## P2 · Bounded validation help

**Example prompt**
```text
I have attempted normalize_phone(phone). The field may contain only ASCII digits, ordinary spaces and hyphens. Remove spaces/hyphens only after checking allowed characters, then require exactly nine digits. Return text including leading zeros. Reject forbidden characters with ValueError("phone characters") and the wrong digit count with ValueError("phone length"). For example "098-234-567" returns "098234567"; "098x234567" must be rejected. My current code is below. Give one hint about a missing check, without replacing my function.
[Paste only your normalize_phone function here.]
```

**Follow-up prompt**
```text
Would your approach reject "098x234567" before removing characters? Explain why keeping only digit matches could hide invalid input.
```

**Prepared response, unverified proposal:**
"Keeping only digits makes phone input consistent."
```python
import re
def proposed_phone(phone):
    # Synthetic proposal, deliberately unverified.
    digits = "".join(re.findall(r"[0-9]", phone))
    if len(digits) != 9:
        raise ValueError("phone length")
    return digits
```
Compare this with the allowed-character rule after your independent attempt.

## P3 · Review the batch importer

**Example prompt**
```text
Review my contact importer against the contract below. It must return (accepted, rejected), preserve order and original 1-based line positions, keep the first valid occurrence of each normalized phone, leave inputs unchanged and continue after invalid lines. Report the smallest concrete input that contradicts a rule. Explain the changed value or line. Do not rewrite the whole feature or change the contract. Use only Python taught through functions, collections, specific exceptions, string methods and simple regex.
[Paste contract.md and your importer functions, using synthetic data only.]
```

**Follow-up prompt**
```text
What happens if the first line is invalid and the second is valid? Separately, compare two differently formatted lines with the same normalized phone. Show expected and actual behavior without changing the requirements.
```

**Prepared response, flawed implementation:**
"This checks duplicates and returns the records processed so far if parsing fails."
```python
def proposed_import(raw_contacts):
    # Synthetic proposal, deliberately flawed. Inspect after your C attempt.
    accepted = []
    rejected = []
    seen = set()
    for line_number, line in enumerate(raw_contacts, start=1):
        try:
            contact = parse_contact(line)
        except ValueError as error:
            rejected.append({"line": line_number, "raw": line, "reason": str(error)})
            return accepted, rejected
        if contact["phone"] in seen:
            rejected.append({"line": line_number, "raw": line, "reason": "duplicate phone"})
        else:
            seen.add(line)
            accepted.append(contact)
    return accepted, rejected
```
It calls your parse_contact. Read only after C. Decide what to keep or correct using your checks.

## P4 · Small refactor

**Example prompt**
```text
My importer passes my checks. Refactor only the repeated construction of rejection dictionaries into make_rejection(line_number, line, reason). Keep every returned key/value, rejection priority, output order, original raw text and line number unchanged. Keep public function names and inputs unchanged. No new libraries, classes or files. Show the changed lines and explain why behavior should stay the same.
[Paste your current importer functions and contract.md.]
```

**Follow-up prompt**
```text
Did you change anything besides dictionary construction? Compare the exact rejected list before and after, including spaces in raw and original line positions.
```

**Prepared response, useful suggestion to verify:**
"Extract a helper returning a dictionary with line, raw and reason. Replace only the two repeated dictionary expressions with calls to that helper. Keep the exception handler inside the loop, retain continue, and leave duplicate tracking unchanged."
Implement the small suggestion yourself. Compare exact outputs before and after, then inspect your diff.

## P5 · Additional test ideas

**Example prompt**
```text
I wrote these checks independently:
[Paste your own input, expected output and reason for each check.]
Suggest two additional cases for this contact-import contract. Include a normal or invalid case and a boundary or ordering case. State which rule each challenges. Do not treat your expected outputs as verified. Do not write an implementation.
[Paste contract.md.]
```

**Follow-up prompt**
```text
Which proposed case tests a rule my current checks do not cover? I will calculate its expected result from the contract before running it.
```

**Prepared response, ideas to evaluate:**
"Try eight and ten normalized digits as well as nine. Try a blank first line followed by a valid line. Try two differently formatted phones that normalize to the same value."
These are ideas, not completed tests. Work out the expected accepted/rejected lists and original positions yourself. Do they add coverage beyond your own cases?

## When the live response differs

Label it observed live, separately from these prepared responses. If it is correct, accept a small checked change and explain the evidence. If it uses untaught tools, request a version within the constraints. If it is long or slow, stop after two minutes and use the corresponding prepared response. Do not try to make a live model produce a particular mistake.
