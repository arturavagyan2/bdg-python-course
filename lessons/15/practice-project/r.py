# Predict the error from `int("many")`, then run it in a scratch cell and catch only that expected type. Print sys.executable in your notebook and with `python -c "import sys; print(sys.executable)"` in the terminal. Are they the same environment? Explain why a mismatch could hide an installed package.
# Optional: Explain why a module imported successfully does not prove its functions return correct values.

import sys
# Predict, handle the expected error, and print the interpreter path.
