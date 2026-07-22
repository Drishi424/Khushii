import os
import json
from dotenv import load_dotenv

load_dotenv()

# Constants
CONTACTS_FILE = "data/contacts.json"

WAKE_WORDS = [
    "hey kushi", "hey kushie", "hey khushi", "hey kushii",
    "hey cuzy", "he khushi",
]

WRITE_KEYWORDS = {
    "write", "application", "letter", "email", "essay", "notice",
    "code", "program", "python", "java", "c++", "cpp", "html", "css",
    "javascript", "sql", "resume", "report", "assignment", "notes",
    "document", "story", "poem"
}

GEMINI_MODEL = "gemini-2.5-flash"

def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        try:
            with open(CONTACTS_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_contacts(contacts):
    os.makedirs(os.path.dirname(CONTACTS_FILE), exist_ok=True)
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f, indent=4)