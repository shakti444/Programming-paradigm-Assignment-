# Contact Management System (Python)

Add, search, update and delete contact details.

## Requirements
Python 3.8+ (Tkinter is included with the standard Windows/macOS installers;
on Linux: `sudo apt install python3-tk`). No other packages needed.

## Run in VS Code
1. File > Open Folder... > select `contact_management_system`
2. Open a terminal (Ctrl + `) and run one of:

| Command | What it runs |
|---|---|
| `python gui_app.py` | GUI version (Tkinter) - main application |
| `python oop_cli.py` | Console version, Object-Oriented paradigm |
| `python procedural_cli.py` | Console version, Procedural paradigm |

(On Mac/Linux use `python3`.)

## Files
- `contact_book.py` - OOP core: `Contact` class, `ContactBook` class (CRUD, validation, JSON storage)
- `gui_app.py` - GUI built on `ContactBook`
- `oop_cli.py` - console app using classes
- `procedural_cli.py` - console app using only functions + dictionaries
- `contacts.json` / `contacts_procedural.json` - created automatically on first save
