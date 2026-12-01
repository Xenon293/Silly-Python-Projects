import re
import tkinter as tk

root = tk.Tk() # Initialize the main window
root.title("Calculator") # This creates the title of the window

display = tk.Entry(root, font=("Arial", 20), justify="right")   # We create a variable called display, 
                                                                # which is an Entry widget that allows the user to input text.
                                                                # We set the font to Arial with a size of 20 and align the text to the right.

display.grid(row=0, column=0, columnspan=4, padx=5, pady=5) # We display the Entry widget on the grid layout of the window, spanning 4 columns and adding padding around it.

def safe_eval(expression):
    """Safely evaluate basic arithmetic expressions."""
    # Allow only: digits, + - * / . (parentheses and spaces optional)
    if not re.match(r'^[\d+\-*/().\s]+$', expression):
        return "Error"
    try:
        result = eval(expression)
        return str(result)
    except:
        return "Error"

def click(key):
    if key == "C":
        display.delete(0, tk.END)
    elif key == "=":
        expression = display.get()
        display.delete(0, tk.END)
        display.insert(tk.END, safe_eval(expression))
    else:
        display.insert(tk.END, key)
            

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "C", "0", "=", "+"
]

for i, button_text in enumerate(buttons):
    row = i // 4   # integer division: which row (0, 1, 2, 3)
    col = i % 4    # modulo: which column (0, 1, 2, 3)
    btn = tk.Button(
        root,
        text=button_text,
        font=("Arial", 15),
        command=lambda k=button_text: click(k)
    )
    btn.grid(row=row + 1, column=col, padx=2, pady=2)  # +1 because row 0 is the display


root.mainloop() #Creates the main loop of the program, which keeps the window open and responsive to user input.