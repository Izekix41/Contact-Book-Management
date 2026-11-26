import json
import os

def check_file_exists(filename):
    return os.path.exists(filename)

class ContactBook:
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contact = {}
        self.load_contacts()
        
    def add_contact(self, name, phone):
        name_clean_add = name.strip().lower()
        if name_clean_add in self.contact:
            print("This Contact name already exists.")
        else:
            self.contact[name_clean_add] = phone
        

    def remove_contact(self, name):
        name_clean_remove = name.strip().lower()
        if name_clean_remove in self.contact:
            print(f"Successfully removed {name_clean_remove} from the contacts")
            self.contact.pop(name_clean_remove)
        else:
            print("contact not found")
        pass
        
    def replace_contact(self, name, new_name, new_phone):
        name_clean_replace = name.strip().lower()
        new_name_clean = new_name.strip().lower()
        if name_clean_replace in self.contact:
            self.contact.pop(name_clean_replace)
            
            self.contact[new_name_clean] = new_phone
            print(f"Successfully replaced '{name}' with '{new_name}'!")
        else:
            print("Contact not found!")
            
    def save_contacts(self):
        with open(self.filename, 'w') as f:
            json.dump(self.contact, f, indent=4)
        pass
        
    def load_contacts(self):
        try:
            with open(self.filename, 'r') as f:
                self.contact = json.load(f)
        except FileNotFoundError:
            self.contact = {}
            
        pass

def main():
    Program_MainStart = True
    while Program_MainStart:
        print("\n---Program initialize (yes/no)---")
        P_start = input("Enter here: ")
        P_start_clean = P_start.strip().lower()
        if P_start_clean == "yes":
            Program_initialize = True
            while Program_initialize:
                print("-----------------------\nContact lists Manager\n-----------------------")
                
                print("1.New File")
                print("2.Load File")
                print("3.Return")
                selection = input("Enter here:  ")
                if selection == "1":
                    filename = input("Enter a filename (e.g. YourContact.json): ").strip() or "YourContact.json"
                    if check_file_exists(filename):
                        print("warning, This file already exists maybe try loading it instead.")
                        continue
                    else:
                        manager = ContactBook(filename)
                        manager.contact = {}
                elif selection == "2":
                    filename = input("Enter the filename to load: ").strip() or "YourContact.json"
                    manager = ContactBook(filename)
                    manager.load_contacts()
                elif selection == "3":
                    print("Returning. . .")
                    break
                else:
                    print("Command Unknown Try again.")
                    continue
               
                Active_Contacts = True
                while Active_Contacts:
                    print(f"\n--- Current Contacts:---")
                    if not manager.contact:
                        print("Your Contact book is empty!")
                    else:
                        for name, phone in manager.contact.items():
                            print(f" • Name: {name.capitalize()} | • Phone: {phone}")
                    print("-----------------------")
                    print("Contact edit:")
                    print("0. Add contacts")
                    print("1. Remove contacts")
                    print("2. Replace contact from an existing one")
                    print("3. Save & exit")
                    action = input("Enter here: ")
                    if action == "0":
                        name = input("Enter Name: ")
                        phone = str(input("Enter  Phone number: "))
                        manager.add_contact(name, phone)
                    elif action == "1":
                        name = input("Enter Name to remove: ")
                        manager.remove_contact(name)
                    elif action == "2":
                            name = input("Enter the current contact to replace: ")
                            new_name = input("Enter your new contact: ")
                            new_phone = str(input("Enter your number: "))
                            manager.replace_contact(name, new_name, new_phone)
                    elif action == "3":
                            manager.save_contacts()
                            print("Contacts Saved! exiting. . .")
                            break
                    else:
                        print("Command Unknown Try again")
                        continue
                break
        elif P_start_clean =="no":
            print("Thank you for using the program. . .")
            break
        else:
            print("Command Unknown Try again")

if __name__ == "__main__":
    main()