# ## E · Build a calculator that can recover · 30 min
# **Goal:** Combine validation, specific handlers and a retry loop.

# Work in practice-project/E/calculator.py. Complete calculate(left, operator, right) for +, -, *, /. Raise ValueError("Unknown operator") for anything else; let division raise ZeroDivisionError naturally. In main: repeat until first input is q; otherwise read an operator and a second number, convert the two texts with float, call calculate in try, handle ValueError and ZeroDivisionError with useful distinct messages, and print the result only in else. After a handled error ask for the next calculation; do not exit or reuse an old result. Keep the main guard so importing calculate asks no questions. Inputs for this lesson are finite numeric text or ordinary invalid text; infinity/nan handling is optional and not part of the required contract.

# **Check:** Try 8 / 2 → 4.0; -3 * 2 → -6.0; 5 / 0 → zero message; bad + 2 → input message; 4 ? 2 → input message; then 7 - 3 → 4.0; q exits. Decimal and zero addition work. Import is silent. Save, commit and push your own file.

# **Extra (optional):** Handle Q as well by explicitly using the already-taught .lower().
def calculate(left, operator, right):
    # Return a result or raise for an unknown operator.
    pass

def main():
    # q at the first-number prompt exits; otherwise keep trying.
    pass

if __name__ == "__main__":
    main()
