"""
Contact Management System - GUI (Tkinter).
Run:  python gui_app.py
"""
import tkinter as tk
from tkinter import ttk, messagebox
from contact_book import ContactBook, ValidationError


class ContactApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Contact Management System")
        self.geometry("880x520")
        self.minsize(780, 460)
        self.book = ContactBook()
        self.selected_id = None

        self.v_name = tk.StringVar()
        self.v_phone = tk.StringVar()
        self.v_email = tk.StringVar()
        self.v_address = tk.StringVar()
        self.v_search = tk.StringVar()
        self.v_search.trace_add("write", lambda *_: self.refresh())

        self._build_ui()
        self.refresh()

    # ---------- layout ----------
    def _build_ui(self):
        form = ttk.LabelFrame(self, text="Contact Details", padding=12)
        form.pack(side="left", fill="y", padx=10, pady=10)

        for row, (label, var) in enumerate([
            ("Name *", self.v_name), ("Phone *", self.v_phone),
            ("Email", self.v_email), ("Address", self.v_address)]):
            ttk.Label(form, text=label).grid(row=row, column=0, sticky="w", pady=6)
            ttk.Entry(form, textvariable=var, width=28).grid(row=row, column=1, pady=6, padx=(8, 0))

        btns = ttk.Frame(form)
        btns.grid(row=4, column=0, columnspan=2, pady=(14, 0))
        ttk.Button(btns, text="Add", width=10, command=self.add).grid(row=0, column=0, padx=3, pady=3)
        ttk.Button(btns, text="Update", width=10, command=self.update).grid(row=0, column=1, padx=3, pady=3)
        ttk.Button(btns, text="Delete", width=10, command=self.delete).grid(row=1, column=0, padx=3, pady=3)
        ttk.Button(btns, text="Clear", width=10, command=self.clear_form).grid(row=1, column=1, padx=3, pady=3)

        right = ttk.Frame(self)
        right.pack(side="right", fill="both", expand=True, padx=(0, 10), pady=10)

        top = ttk.Frame(right)
        top.pack(fill="x")
        ttk.Label(top, text="Search:").pack(side="left")
        ttk.Entry(top, textvariable=self.v_search).pack(side="left", fill="x", expand=True, padx=8)

        cols = ("name", "phone", "email", "address")
        self.tree = ttk.Treeview(right, columns=cols, show="headings", selectmode="browse")
        for col, w in zip(cols, (140, 110, 170, 150)):
            self.tree.heading(col, text=col.title())
            self.tree.column(col, width=w)
        scroll = ttk.Scrollbar(right, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side="left", fill="both", expand=True, pady=(10, 0))
        scroll.pack(side="right", fill="y", pady=(10, 0))
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.status = tk.StringVar()
        ttk.Label(self, textvariable=self.status, relief="sunken", anchor="w").pack(
            side="bottom", fill="x")

    # ---------- helpers ----------
    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        results = self.book.search(self.v_search.get())
        for c in results:
            self.tree.insert("", "end", iid=str(c.id),
                             values=(c.name, c.phone, c.email, c.address))
        self.status.set(f"{len(results)} contact(s) shown, {len(self.book.contacts)} total")

    def clear_form(self):
        self.selected_id = None
        for v in (self.v_name, self.v_phone, self.v_email, self.v_address):
            v.set("")
        self.tree.selection_remove(self.tree.selection())

    def on_select(self, _event):
        sel = self.tree.selection()
        if not sel:
            return
        c = self.book.get(int(sel[0]))
        if c:
            self.selected_id = c.id
            self.v_name.set(c.name)
            self.v_phone.set(c.phone)
            self.v_email.set(c.email)
            self.v_address.set(c.address)

    def _fields(self):
        return (self.v_name.get(), self.v_phone.get(),
                self.v_email.get(), self.v_address.get())

    # ---------- actions ----------
    def add(self):
        try:
            c = self.book.add(*self._fields())
        except ValidationError as e:
            messagebox.showerror("Invalid input", str(e))
            return
        self.refresh()
        self.clear_form()
        self.status.set(f"Added '{c.name}'.")

    def update(self):
        if self.selected_id is None:
            messagebox.showinfo("Update", "Select a contact from the list first.")
            return
        try:
            c = self.book.update(self.selected_id, *self._fields())
        except ValidationError as e:
            messagebox.showerror("Invalid input", str(e))
            return
        self.refresh()
        self.status.set(f"Updated '{c.name}'.")

    def delete(self):
        if self.selected_id is None:
            messagebox.showinfo("Delete", "Select a contact from the list first.")
            return
        c = self.book.get(self.selected_id)
        if messagebox.askyesno("Confirm delete", f"Delete '{c.name}'?"):
            self.book.delete(self.selected_id)
            self.clear_form()
            self.refresh()
            self.status.set(f"Deleted '{c.name}'.")


if __name__ == "__main__":
    ContactApp().mainloop()
