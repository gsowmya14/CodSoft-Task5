import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os


class ContactBook:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book")
        self.root.geometry("500x400")

        self.data_file = "contacts.json"
        self.contacts = self.load_contacts()

        #color
        self.root.configure(bg="light green")

        # UI Elements
        self.listbox = tk.Listbox(root, width=50, height=15)
        self.listbox.pack(pady=10)

        self.refresh_listbox()

        btn_frame = tk.Frame(root)
        btn_frame.pack()

        tk.Button(btn_frame, text="Add Contact", width=15, command=self.add_contact).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="View Contact", width=15, command=self.view_contact).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Search Contact", width=15, command=self.search_contact).grid(row=0, column=2, padx=5, pady=5)

        tk.Button(btn_frame, text="Update Contact", width=15, command=self.update_contact).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Delete Contact", width=15, command=self.delete_contact).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Exit", width=15, command=root.quit).grid(row=1, column=2, padx=5, pady=5)

    def load_contacts(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                return json.load(f)
        return {}

    def save_contacts(self):
        with open(self.data_file, "w") as f:
            json.dump(self.contacts, f, indent=4)

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        for name, details in self.contacts.items():
            self.listbox.insert(tk.END, f"{name} - {details['phone']}")

    def add_contact(self):
        name = simpledialog.askstring("Input", "Enter Name:")
        if not name:
            return
        phone = simpledialog.askstring("Input", "Enter Phone Number:")
        email = simpledialog.askstring("Input", "Enter Email:")
        address = simpledialog.askstring("Input", "Enter Address:")

        self.contacts[name] = {"phone": phone, "email": email, "address": address}
        self.save_contacts()
        self.refresh_listbox()
        messagebox.showinfo("Success", "Contact added successfully!")

    def view_contact(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Error", "Please select a contact to view")
            return

        name = list(self.contacts.keys())[selected[0]]
        details = self.contacts[name]
        messagebox.showinfo("Contact Details",
                            f"Name: {name}\nPhone: {details['phone']}\nEmail: {details['email']}\nAddress: {details['address']}")

    def search_contact(self):
        query = simpledialog.askstring("Search", "Enter name or phone number:")
        if not query:
            return

        results = []
        for name, details in self.contacts.items():
            if query.lower() in name.lower() or query in details["phone"]:
                results.append(f"{name} - {details['phone']}")

        if results:
            messagebox.showinfo("Search Results", "\n".join(results))
        else:
            messagebox.showinfo("Search Results", "No contact found.")

    def update_contact(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Error", "Please select a contact to update")
            return

        name = list(self.contacts.keys())[selected[0]]
        details = self.contacts[name]

        new_phone = simpledialog.askstring("Update", f"Enter new Phone ({details['phone']}):") or details['phone']
        new_email = simpledialog.askstring("Update", f"Enter new Email ({details['email']}):") or details['email']
        new_address = simpledialog.askstring("Update", f"Enter new Address ({details['address']}):") or details['address']

        self.contacts[name] = {"phone": new_phone, "email": new_email, "address": new_address}
        self.save_contacts()
        self.refresh_listbox()
        messagebox.showinfo("Success", "Contact updated successfully!")

    def delete_contact(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Error", "Please select a contact to delete")
            return

        name = list(self.contacts.keys())[selected[0]]
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {name}?")
        if confirm:
            del self.contacts[name]
            self.save_contacts()
            self.refresh_listbox()
            messagebox.showinfo("Success", "Contact deleted successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBook(root)
    root.mainloop()
    