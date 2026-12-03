import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
import json
import os

DATA_FILE = "data.json"

class NotebookTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Notebook Lending Tracker")
        self.entries = {}
        self.selected_item = None
        self.counter = 1

        self.columns = [
            "ID", "Item Name", "Lender",
            "Borrower","Date Taken" , "Due Date", "Returned On"
        ]

        self.build_gui()
        self.load_data()
        self.root.bind("<Control-s>", lambda e: self.save_data())

    def show_notification(self, message, color="#4CAF50"):
        notif = tk.Label(self.root, text=message, bg=color, fg="white", font=("Helvetica", 10, "bold"))
        notif.pack(pady=5)
        self.root.after(2000, notif.destroy)

    def build_gui(self):
        self.root.configure(bg="#eaf6f6")
        title = tk.Label(self.root, text="Notebook Lending Tracker", font=("Helvetica", 20, "bold"), bg="#eaf6f6", fg="#0f3057")
        title.pack(pady=10)

        form_frame = tk.Frame(self.root, bg="#eaf6f6")
        form_frame.pack(padx=10, pady=10, fill="x")

        for idx, col in enumerate(self.columns):
            lbl = tk.Label(form_frame, text=col, bg="#eaf6f6", fg="#00587a", font=("Helvetica", 10))
            lbl.grid(row=0, column=idx, padx=5, sticky="w")
            if col in ["Due Date", "Returned On", "Date Taken"]:
                entry = DateEntry(form_frame, width=13, background='darkblue', foreground='white', borderwidth=2)
            elif col == "ID":
                entry = tk.Entry(form_frame, width=10, bg="#f0f0f0", fg="#555", relief="flat", state='readonly')
            else:
                entry = tk.Entry(form_frame, width=15, bg="#ffffff", fg="#333", relief="groove", borderwidth=2)
            entry.grid(row=1, column=idx, padx=5, pady=5)
            self.entries[col] = entry

        btn_frame = tk.Frame(self.root, bg="#eaf6f6")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="➕ Add", command=self.add_record, bg="#28a745", fg="white", padx=10).pack(side="left", padx=5)
        tk.Button(btn_frame, text="✏️ Edit", command=self.edit_record, bg="#007bff", fg="white", padx=10).pack(side="left", padx=5)
        tk.Button(btn_frame, text="🗑️ Delete", command=self.delete_record, bg="#dc3545", fg="white", padx=10).pack(side="left", padx=5)
        tk.Button(btn_frame, text="💾 Save (Ctrl+S)", command=self.save_data, bg="#6f42c1", fg="white", padx=10).pack(side="left", padx=5)

        style = ttk.Style()
        style.configure("Treeview",
                        background="#ffffff",
                        foreground="#212529",
                        rowheight=26,
                        fieldbackground="#ffffff",
                        font=("Helvetica", 10))
        style.map("Treeview",
                  background=[("selected", "#d1ecf1")],
                  foreground=[("selected", "#0c5460")])

        self.tree = ttk.Treeview(self.root, columns=self.columns, show="headings")
        for col in self.columns:
            self.tree.heading(col, text=col, command=lambda _col=col: self.sort_column(_col, False))
            self.tree.column(col, width=120, anchor="w")
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.select_item)

    def add_record(self):
        id_val = str(self.counter)
        self.entries["ID"].config(state="normal")
        self.entries["ID"].delete(0, tk.END)
        self.entries["ID"].insert(0, id_val)
        self.entries["ID"].config(state="readonly")

        values = [self.entries[col].get() for col in self.columns]
        if any(val.strip() == "" for val in values):
            self.show_notification("Fill all fields to add.", color="#ffc107")
            return
        self.tree.insert("", "end", values=values)
        self.counter += 1
        for col in self.columns:
            if col != "ID":
                self.entries[col].delete(0, tk.END)
        self.show_notification("Record added successfully.")

    def edit_record(self):
        if not self.selected_item:
            self.show_notification("Select a row to edit.", color="#ffc107")
            return
        values = [self.entries[col].get() for col in self.columns]
        if any(val.strip() == "" for val in values):
            self.show_notification("All fields required for editing.", color="#ffc107")
            return
        self.tree.item(self.selected_item, values=values)
        for col in self.columns:
            if col != "ID":
                self.entries[col].delete(0, tk.END)
        self.selected_item = None
        self.show_notification("Record updated successfully.")

    def delete_record(self):
        if not self.selected_item:
            self.show_notification("Select a row to delete.", color="#ffc107")
            return
        self.tree.delete(self.selected_item)
        self.selected_item = None
        self.show_notification("Record deleted.", color="#dc3545")

    def save_data(self):
        all_data = []
        for child in self.tree.get_children():
            all_data.append(self.tree.item(child)["values"])
        with open(DATA_FILE, "w") as f:
            json.dump(all_data, f, indent=4)
        self.show_notification("Data saved to JSON.")

    def load_data(self):
        if not os.path.exists(DATA_FILE):
            return
        with open(DATA_FILE, "r") as f:
            try:
                data = json.load(f)
                for row in data:
                    self.tree.insert("", "end", values=row)
                if data:
                    last_id = max(int(row[0]) for row in data)
                    self.counter = last_id + 1
            except json.JSONDecodeError:
                self.show_notification("Error reading JSON file.", color="#dc3545")

    def select_item(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        self.selected_item = selected
        values = self.tree.item(selected)["values"]
        for idx, col in enumerate(self.columns):
            self.entries[col].config(state="normal")
            self.entries[col].delete(0, tk.END)
            self.entries[col].insert(0, values[idx])
            if col == "ID":
                self.entries[col].config(state="readonly")

    def sort_column(self, col, reverse):
        l = [(self.tree.set(k, col), k) for k in self.tree.get_children("")]
        l.sort(reverse=reverse)
        for index, (val, k) in enumerate(l):
            self.tree.move(k, "", index)
        self.tree.heading(col, command=lambda: self.sort_column(col, not reverse))

if __name__ == "__main__":
    from tkcalendar import Calendar, DateEntry
    root = tk.Tk()
    app = NotebookTrackerApp(root)
    root.mainloop()
