from importer import import_contacts
from contacts import find_contact

raw_contacts = [
    " Mina | 091-123-456 ",
    "OMAR|099 222 333",
    "mina|091123456",
    "Lilit|",
    "invalid record",
]

if __name__ == "__main__":
    accepted, rejected = import_contacts(raw_contacts)
    print("Accepted:", accepted)
    print("Rejected:", rejected)
    print("Find Mina:", find_contact(accepted, "Mina"))
