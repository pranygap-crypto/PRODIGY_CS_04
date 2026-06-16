import tkinter as tk

def key_pressed(event):
    output.insert(tk.END, f"Key pressed: {event.keysym}\n")
    output.see(tk.END)

root = tk.Tk()
root.title("Keyboard Event Viewer")
root.geometry("400x300")

label = tk.Label(root, text="Click here and press keys")
label.pack(pady=10)

output = tk.Text(root, height=12, width=40)
output.pack(pady=10)

root.bind("<Key>", key_pressed)

root.mainloop()