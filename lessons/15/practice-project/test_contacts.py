# In `practice-project/test_contacts.py`, create a fixture called contacts that returns two contact dictionaries with different names and phones. Write one test that updates the first phone using update_phone and checks it. Write another that sees the original phone from the fixture. Run either test alone, then both. Both must pass without depending on order. Import the functions from contacts.py; the fixture name and module name may be the same because the function is imported explicitly.
# Optional: Run the two node IDs in reverse order from the terminal.

import pytest
from contacts import find_contact, update_phone

# Register a contacts fixture; request it by name in both test parameters.
