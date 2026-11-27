import tkinter as tk

root = tk.Tk() # Initialize the main window
root.title("Calculator") # This creates the title of the window

display = tk.Entry(root, font=("Arial", 20), justify="right")   # We create a variable called display, 
                                                                # which is an Entry widget that allows the user to input text.
                                                                # We set the font to Arial with a size of 20 and align the text to the right.

display.grid(row=0, column=0, columnspan=4, padx=5, pady=5) # We display the Entry widget on the grid layout of the window, spanning 4 columns and adding padding around it.

def click(key):
    if key == "=":
        try:
            result = eval(display.get())
            display.delete(0, tk.END)
            display.insert(tk.END, str(result))
            
        except Exception:
            display.delete(0, tk.END)   
            display.insert(tk.END, "Error")
        else:
            display.insert(tk.END, key)
            
            

butons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "C", "0", "=", "+"
]






root.mainloop() #Creates the main loop of the program, which keeps the window open and responsive to user input.