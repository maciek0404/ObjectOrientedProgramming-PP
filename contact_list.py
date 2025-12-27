from contact import Contact

class Contact_List:
    def __init__(self):
        self.contacts = []
    
    def add_contact(self, contact):
        self.contacts.append(contact)

    def show_contacts(self):
        print("Lista kontaktów:")
        print("-" * 55)
        for contact in self.contacts:
            print(contact)