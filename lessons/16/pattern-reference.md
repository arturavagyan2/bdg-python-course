# Lesson 16 · Small string and pattern reference
Use string methods for known separators, prefixes and suffixes. Use re when you need a repeating shape. Work on text in memory today; Lesson 22 reuses this in log files.

| Need | Operation | Important distinction |
|---|---|---|
| Outer whitespace | text.strip() | Does not remove internal whitespace. |
| Case | text.lower() / text.upper() | Returns new text. |
| Pieces / recombine | text.split() / " ".join(parts) | join combines strings; no-argument split handles whitespace runs. |
| Fixed change / edge | replace / startswith / endswith | Prefer these to regex when sufficient. |
| Position | text.find(part) | Zero is found; -1 is absent. |
| Display | f"{value:7.2f}" | Minimum width 7, two decimal places. |
| First shape / all | re.search / re.findall | Match or None versus list. |
| Entire value | re.fullmatch | Matching a fragment is not validation. |

## Build a pattern a piece at a time
| Pattern part | Meaning |
|---|---|
| r"..." | Raw Python string; retains backslashes for re. |
| [A-Z], [0-9] | One uppercase ASCII letter / ASCII digit. |
| \d, \w, \s | Decimal digit / Unicode letter-digit-underscore / whitespace. \w is one character, not an entire word. |
| +, *, ? | One or more / zero or more / optional preceding item. |
| {3}, {2,4}, {2,} | Exactly 3 / 2 through 4 / at least 2 repeats. |
| . / \. | Any character except newline / literal dot. |
| \b | Word boundary; underscore counts as a word character. |
| (part) | Capturing group: group(1), group(2), etc.; group(0) is the whole match. |

With no capture groups, findall returns full matching strings. With two groups, it returns tuples of their strings. A failed search/fullmatch returns None; guard it before group(). Do not use an unescaped dot where you require a literal dot. search may extract a fragment from a larger token. fullmatch covers the complete input without a separate ^/$ rule.

These patterns are limited classroom rules:
```python
email_like = r"[A-Za-z0-9_.+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}"
phone = r"[0-9]{3}-[0-9]{6}"
```
Neither proves an address exists or conforms to every real-world standard. For phone numbers, follow the format actually required by your application; this is not a national numbering policy. Extraction can return matching fragments inside a larger string.
