def find_contact(contacts, name):
    for contact in contacts:
        if contact["name"] == name:
            return contact
    return None

def update_phone(contacts, name, phone):
    contact = find_contact(contacts, name)
    if contact is None:
        raise ValueError("Contact not found")
    contact["phone"] = phone
    return contact
