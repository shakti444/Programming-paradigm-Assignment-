"""Contact Management System - console version (Object-Oriented paradigm).
Run:  python oop_cli.py"""
from contact_book import ContactBook, ValidationError


def show(contacts):
    if not contacts:
        print("  (no contacts found)")
    for c in contacts:
        print(f"  [{c.id}] {c.name} | {c.phone} | {c.email or '-'} | {c.address or '-'}")


def main():
    book = ContactBook()
    menu = "\n1.Add  2.View all  3.Search  4.Update  5.Delete  0.Exit\n> "
    while True:
        choice = input(menu).strip()
        try:
            if choice == "1":
                c = book.add(input("Name: "), input("Phone: "),
                             input("Email (optional): "), input("Address (optional): "))
                print(f"Added '{c.name}' with id {c.id}.")
            elif choice == "2":
                show(book.all())
            elif choice == "3":
                show(book.search(input("Search text: ")))
            elif choice == "4":
                cid = int(input("Contact id to update: "))
                old = book.get(cid)
                if old is None:
                    print("No such contact.")
                    continue
                print("Press Enter to keep the current value.")
                name = input(f"Name [{old.name}]: ") or old.name
                phone = input(f"Phone [{old.phone}]: ") or old.phone
                email = input(f"Email [{old.email}]: ") or old.email
                addr = input(f"Address [{old.address}]: ") or old.address
                book.update(cid, name, phone, email, addr)
                print("Updated.")
            elif choice == "5":
                c = book.delete(int(input("Contact id to delete: ")))
                print(f"Deleted '{c.name}'.")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
        except (ValidationError, KeyError) as e:
            print("Error:", e)
        except ValueError:
            print("Error: please enter a valid number for the id.")


if __name__ == "__main__":
    main()
