"""Contact Management System - console version (Procedural paradigm).
Same features as oop_cli.py, written with plain functions and a list of
dictionaries - useful for the paradigm comparison in the report.
Run:  python procedural_cli.py"""
import json
import os
import re

FILE = os.path.join(os.path.dirname(__file__), "contacts_procedural.json")


def load_contacts():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []


def save_contacts(contacts):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2)


def valid_phone(phone):
    return re.fullmatch(r"\+?\d{7,15}", re.sub(r"[\s\-()]", "", phone)) is not None


def add_contact(contacts):
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    if not name or not valid_phone(phone):
        print("Error: name is required and phone must have 7-15 digits.")
        return
    new_id = max((c["id"] for c in contacts), default=0) + 1
    contacts.append({"id": new_id, "name": name, "phone": phone,
                     "email": input("Email (optional): ").strip(),
                     "address": input("Address (optional): ").strip()})
    save_contacts(contacts)
    print("Contact added.")


def print_contacts(contacts):
    if not contacts:
        print("  (no contacts found)")
    for c in contacts:
        print(f"  [{c['id']}] {c['name']} | {c['phone']} | {c['email'] or '-'} | {c['address'] or '-'}")


def search_contacts(contacts):
    q = input("Search text: ").strip().lower()
    print_contacts([c for c in contacts
                    if q in c["name"].lower() or q in c["phone"] or q in c["email"].lower()])


def find_by_id(contacts, cid):
    for c in contacts:
        if c["id"] == cid:
            return c
    return None


def update_contact(contacts):
    try:
        c = find_by_id(contacts, int(input("Contact id to update: ")))
    except ValueError:
        print("Invalid id.")
        return
    if c is None:
        print("No such contact.")
        return
    print("Press Enter to keep the current value.")
    for field in ("name", "phone", "email", "address"):
        new = input(f"{field.title()} [{c[field]}]: ").strip()
        if new:
            if field == "phone" and not valid_phone(new):
                print("Invalid phone; kept old value.")
                continue
            c[field] = new
    save_contacts(contacts)
    print("Contact updated.")


def delete_contact(contacts):
    try:
        c = find_by_id(contacts, int(input("Contact id to delete: ")))
    except ValueError:
        print("Invalid id.")
        return
    if c is None:
        print("No such contact.")
        return
    contacts.remove(c)
    save_contacts(contacts)
    print("Contact deleted.")


def main():
    contacts = load_contacts()
    while True:
        choice = input("\n1.Add  2.View all  3.Search  4.Update  5.Delete  0.Exit\n> ").strip()
        if choice == "1": add_contact(contacts)
        elif choice == "2": print_contacts(sorted(contacts, key=lambda c: c["name"].lower()))
        elif choice == "3": search_contacts(contacts)
        elif choice == "4": update_contact(contacts)
        elif choice == "5": delete_contact(contacts)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
