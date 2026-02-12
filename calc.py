import tkinter as tk

root = tk.Tk()
root.title("Modern Calculator")
root.config(bg="#1e1e1e")  # Deeper dark theme
root.resizable(False, False)

# --- Styling Constants ---
COLOR_BG = "#1e1e1e"
COLOR_DISPLAY = "#252526"
COLOR_TEXT = "#ffffff"
COLOR_OPERATOR = "#ff9500"
COLOR_NUMBER = "#333333"
COLOR_CLEAR = "#ff3b30"
FONT_MAIN = ("Segoe UI", 16)
FONT_ENTRY = ("Segoe UI", 24, "bold")

# --- Logic (Unchanged) ---
entry = tk.Entry(root, font=FONT_ENTRY, bg=COLOR_DISPLAY, fg=COLOR_TEXT, 
                bd=0, justify="right", insertbackground="white")
entry.grid(row=0, column=0, columnspan=4, pady=20, padx=15, sticky="nsew")

def press(v):
    entry.insert(tk.END, v)

def clear():
    entry.delete(0, tk.END)

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# --- UI Improvements ---
def on_enter(e):
    e.widget['background'] = '#4a4a4a'

def on_leave(e, color):
    e.widget['background'] = color

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

r = 1
c = 0

for b in buttons:
    # Logic routing
    cmd = calc if b == "=" else lambda x=b: press(x)
    
    # Styling logic
    bg_color = COLOR_OPERATOR if b in "/-+=*" else COLOR_NUMBER
    
    btn = tk.Button(root, text=b, width=5, height=2, command=cmd, 
                    font=FONT_MAIN, bg=bg_color, fg=COLOR_TEXT, 
                    bd=0, cursor="hand2", activebackground="#505050")
    btn.grid(row=r, column=c, pady=4, padx=4, sticky="nsew")
    
    # Bind hover effects
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", lambda e, color=bg_color: on_leave(e, color))
    
    c += 1
    if c == 4:
        c = 0
        r += 1

# Clear Button with consistent styling
clear_btn = tk.Button(root, text="CLEAR", command=clear, font=FONT_MAIN, 
                        bg=COLOR_CLEAR, fg=COLOR_TEXT, bd=0, cursor="hand2",
                        activebackground="#ff6666")
clear_btn.grid(row=r, column=0, columnspan=4, pady=10, padx=4, sticky="nsew")

root.mainloop()