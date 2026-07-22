import pywhatkit
from config import load_contacts, save_contacts

contacts = load_contacts()

def save_contact(name, number):
    if not number.startswith("+"):
        number = "+91" + number
    contacts[name.lower()] = number
    save_contacts(contacts)
    print(f"Saved contact: {name} -> {number}")

def whatsapp_message(contact_or_number, message):
    recipient = contact_or_number.lower()
    if recipient in contacts:
        number = contacts[recipient]
    else:
        number = contact_or_number.replace(" ", "")
        if number.isdigit() and len(number) == 10:
            number = "+91" + number
        elif number.isdigit() and len(number) > 10:
            number = "+" + number
        elif not number.startswith("+"):
            print(f"Contact '{contact_or_number}' not found.")
            return
    print(f"Sending WhatsApp message to {number}")
    try:
        pywhatkit.sendwhatmsg_instantly(
            number, message, wait_time=10, tab_close=False
        )
        print("WhatsApp message sent!")
    except Exception as e:
        print(f"WhatsApp error: {e}")