import wikipedia
import tkinter as tk
from tkinter import scrolledtext

def search_wikipedia():
    query = entry.get()
    try:
        query = query.replace("what are", "")
        query = query.replace("what is", "")
        query = query.replace("who are", "")
        query = query.replace("who is", "")
        result = wikipedia.summary(query, sentences=5)
        text.delete(1.0, tk.END)  # Clear previous results
        text.insert(tk.END, result)
    except wikipedia.exceptions.DisambiguationError as e:
        text.delete(1.0, tk.END)
        text.insert(tk.END, "Error: Your query is ambiguous. Please provide more specific details.")
    except wikipedia.exceptions.PageError as e:
        text.delete(1.0, tk.END)
        text.insert(tk.END, "Error: Your query is not in my database.")
    except Exception as e:
        text.delete(1.0, tk.END)
        text.insert(tk.END, f"Error: {e}\nCheck your network connection and try again.")

# Create the main window
window = tk.Tk()
window.title("Wikipedia Search")

# Create and place widgets
label = tk.Label(window, text="Enter your query:")
label.pack(pady=10)

entry = tk.Entry(window, width=50)
entry.pack(pady=10)

search_button = tk.Button(window, text="Search", command=search_wikipedia)
search_button.pack(pady=10)

text = scrolledtext.ScrolledText(window, width=80, height=10, wrap=tk.WORD)
text.pack(pady=10)

# Run the Tkinter event loop
window.mainloop()
