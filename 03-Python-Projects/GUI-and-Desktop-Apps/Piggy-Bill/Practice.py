import tkinter as tk
from tkinter import ttk
import json

class BillBook:
    def __init__(self, root):
        self.root = root
        self.root.title("Bill Book")
        
        # Initialize variables
        self.data = []
        
        # Load existing data
        self.load_data()
        
        # Create style
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", background="#D3D3D3", foreground="black", rowheight=25, fieldbackground="#D3D3D3")
        self.style.map("Treeview", background=[('selected', '#347083')])
        
        # Create treeview to display data
        self.tree = ttk.Treeview(root, columns=("Date", "Amount", "Purpose", "Payer"), show="headings")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Amount", text="Amount")
        self.tree.heading("Purpose", text="Purpose")
        self.tree.heading("Payer", text="Payer")
        self.tree.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(root, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=0, column=4, sticky="ns")
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Add buttons
        add_button = tk.Button(root, text="Add Data", command=self.add_data, bg="#4CAF50", fg="white", padx=10, pady=5)
        add_button.grid(row=1, column=0, padx=5, pady=5, sticky="ew")
        edit_button = tk.Button(root, text="Edit Data", command=self.edit_data, bg="#FFD700", fg="black", padx=10, pady=5)
        edit_button.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
        delete_button = tk.Button(root, text="Delete Data", command=self.delete_data, bg="#FF5733", fg="white", padx=10, pady=5)
        delete_button.grid(row=1, column=2, padx=5, pady=5, sticky="ew")
        
        # Populate treeview with existing data
        self.populate_treeview()
        
        # Save data when closing the window
        root.protocol("WM_DELETE_WINDOW", self.save_data)
        
        # Bind double click event to treeview rows
        self.tree.bind("<Double-1>", self.edit_data)
        
    def load_data(self):
        try:
            with open("bill_data.json", "r") as file:
                self.data = json.load(file)
        except FileNotFoundError:
            pass
    
    def save_data(self):
        with open("bill_data.json", "w") as file:
            json.dump(self.data, file)
        self.root.destroy()
        
    def populate_treeview(self):
        for item in self.data:
            self.tree.insert("", "end", values=(item["Date"], item["Amount"], item["Purpose"], item["Payer"]))
            
    def add_data(self):
        add_window = tk.Toplevel(self.root)
        add_window.title("Add Data")
        add_window.geometry("300x200")
        
        # Labels and entry fields
        date_label = tk.Label(add_window, text="Date:")
        date_label.grid(row=0, column=0, padx=5, pady=5)
        date_entry = tk.Entry(add_window)
        date_entry.grid(row=0, column=1, padx=5, pady=5)
        
        amount_label = tk.Label(add_window, text="Amount:")
        amount_label.grid(row=1, column=0, padx=5, pady=5)
        amount_entry = tk.Entry(add_window)
        amount_entry.grid(row=1, column=1, padx=5, pady=5)
        
        purpose_label = tk.Label(add_window, text="Purpose:")
        purpose_label.grid(row=2, column=0, padx=5, pady=5)
        purpose_entry = tk.Entry(add_window)
        purpose_entry.grid(row=2, column=1, padx=5, pady=5)
        
        payer_label = tk.Label(add_window, text="Payer:")
        payer_label.grid(row=3, column=0, padx=5, pady=5)
        payer_entry = tk.Entry(add_window)
        payer_entry.grid(row=3, column=1, padx=5, pady=5)
        
        # Function to add data
        def add():
            data_entry = {
                "Date": date_entry.get(),
                "Amount": amount_entry.get(),
                "Purpose": purpose_entry.get(),
                "Payer": payer_entry.get()
            }
            self.data.append(data_entry)
            self.tree.insert("", "end", values=(data_entry["Date"], data_entry["Amount"], data_entry["Purpose"], data_entry["Payer"]))
            add_window.destroy()
        
        # Add button
        add_button = tk.Button(add_window, text="Add", command=add, bg="#4CAF50", fg="white", padx=10, pady=5)
        add_button.grid(row=4, columnspan=2, padx=5, pady=5)
        
    def edit_data(self, event=None):
        selected_item = self.tree.selection()
        if selected_item:
            index = self.tree.index(selected_item)  # Get the index of the selected item
            item_to_edit = self.data[index]
            edit_window = tk.Toplevel(self.root)
            edit_window.title("Edit Data")
            edit_window.geometry("300x200")

            # Labels and entry fields
            date_label = tk.Label(edit_window, text="Date:")
            date_label.grid(row=0, column=0, padx=5, pady=5)
            date_entry = tk.Entry(edit_window)
            date_entry.grid(row=0, column=1, padx=5, pady=5)
            date_entry.insert(0, item_to_edit["Date"])

            amount_label = tk.Label(edit_window, text="Amount:")
            amount_label.grid(row=1, column=0, padx=5, pady=5)
            amount_entry = tk.Entry(edit_window)
            amount_entry.grid(row=1, column=1, padx=5, pady=5)
            amount_entry.insert(0, item_to_edit["Amount"])

            purpose_label = tk.Label(edit_window, text="Purpose:")
            purpose_label.grid(row=2, column=0, padx=5, pady=5)
            purpose_entry = tk.Entry(edit_window)
            purpose_entry.grid(row=2, column=1, padx=5, pady=5)
            purpose_entry.insert(0, item_to_edit["Purpose"])

            payer_label = tk.Label(edit_window, text="Payer:")
            payer_label.grid(row=3, column=0, padx=5, pady=5)
            payer_entry = tk.Entry(edit_window)
            payer_entry.grid(row=3, column=1, padx=5, pady=5)
            payer_entry.insert(0, item_to_edit["Payer"])

            # Function to save edited data
            def save_edit():
                self.data[index] = {
                    "Date": date_entry.get(),
                    "Amount": amount_entry.get(),
                    "Purpose": purpose_entry.get(),
                    "Payer": payer_entry.get()
                }
                self.tree.item(selected_item, values=(self.data[index]["Date"], self.data[index]["Amount"], self.data[index]["Purpose"], self.data[index]["Payer"]))
                edit_window.destroy()

            # Save button
            save_button = tk.Button(edit_window, text="Save", command=save_edit, bg="#4CAF50", fg="white", padx=10, pady=5)
            save_button.grid(row=4, columnspan=2, padx=5, pady=5)
        
    def delete_data(self):
        selected_item = self.tree.selection()
        if selected_item:
            index = self.tree.index(selected_item)  # Get the index of the selected item
            del self.data[index]
            self.tree.delete(selected_item)
        
root = tk.Tk()
app = BillBook(root)
root.mainloop()
