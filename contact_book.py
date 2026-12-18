"""
Object-Oriented core of the Contact Management System.
Handles data storage (JSON file), validation and the CRUD operations:
Add, Search, Update, Delete.
"""
import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path

DATA_FILE = Path(__file__).parent / "contacts.json"


class ValidationError(ValueError):
    """Raised when contact data is invalid."""


@dataclass
class Contact:
    id: int
    name: str
    phone: str
    email: str = ""
    address: str = ""


class ContactBook:
    def __init__(self, path=DATA_FILE):
        self.path = Path(path)
        self.contacts = []
        self._load()

    # ---------- storage ----------
    def _load(self):
        if self.path.exists():
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    self.contacts = [Contact(**c) for c in json.load(f)]
            except (json.JSONDecodeError, TypeError):
                self.contacts = []

    def _save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([asdict(c) for c in self.contacts], f, indent=2)

    # ---------- validation ----------
    def _validate(self, name, phone, email, ignore_id=None):
        name, phone, email = name.strip(), phone.strip(), email.strip()
        if not name:
            raise ValidationError("Name cannot be empty.")
        digits = re.sub(r"[\s\-()]", "", phone)
        if not re.fullmatch(r"\+?\d{7,15}", digits):
            raise ValidationError("Phone must have 7-15 digits (optional leading +).")
        if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            raise ValidationError("Email address is not valid.")
        for c in self.contacts:
            if c.id != ignore_id and re.sub(r"[\s\-()]", "", c.phone) == digits:
                raise ValidationError(f"Phone number already saved for '{c.name}'.")
        return name, digits, email

    # ---------- CRUD ----------
    def add(self, name, phone, email="", address=""):
        name, phone, email = self._validate(name, phone, email)
        new_id = max((c.id for c in self.contacts), default=0) + 1
        contact = Contact(new_id, name, phone, email, address.strip())
        self.contacts.append(contact)
        self._save()
        return contact

    def all(self):
        return sorted(self.contacts, key=lambda c: c.name.lower())

    def get(self, contact_id):
        for c in self.contacts:
            if c.id == contact_id:
                return c
        return None

    def search(self, query):
        q = query.strip().lower()
        if not q:
            return self.all()
        return [c for c in self.all()
                if q in c.name.lower() or q in c.phone or q in c.email.lower()
                or q in c.address.lower()]

    def update(self, contact_id, name, phone, email="", address=""):
        contact = self.get(contact_id)
        if contact is None:
            raise KeyError(f"No contact with id {contact_id}.")
        name, phone, email = self._validate(name, phone, email, ignore_id=contact_id)
        contact.name, contact.phone = name, phone
        contact.email, contact.address = email, address.strip()
        self._save()
        return contact

    def delete(self, contact_id):
        contact = self.get(contact_id)
        if contact is None:
            raise KeyError(f"No contact with id {contact_id}.")
        self.contacts.remove(contact)
        self._save()
        return contact
