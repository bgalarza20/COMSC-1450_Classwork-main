'''

import tkinter as tk
def on_click():
    x = "You have picked"
    if cv.get() == 1:
        x = x + " Python"
    if cv1.get() == 1:
            x = x + " Java"
    if cv2.get() == 1:
                x = x + "C++"
    l2.config(text=x)

root = tk.Tk()
root.title("GUI")
root.geometry("400x400")

l1 = tk.Label(root, text="Pick a course")
l1.pack()

cv = tk.IntVar()
cv1= tk.IntVar()
cv2 = tk.IntVar()


cb1 = tk.Checkbutton(root, text="Python Class", variable=cv)
cb1.pack()

cb2 = tk.Checkbutton(root, text="Java Class", variable=cb1)
cb2.pack()
cb3 = tk.Checkbutton(root, text=" C++", variable=cb2)
cb3.pack()

b = tk.Button(root, text= "Ok" , command= on_click)
b.pack()
l2 = tk.Label(root)
l2.pack()
root.mainloop()


'''

#2 
import tkinter as tk
def on_click():
    print(e.get())
    x = float(e.get())
    if r.get() == "Euro":
        result = x * 0.92
    elif r.get() == "CAD":
        result = x * 0.52
    elif r.get() == "AUD":
        result = x * 0.62
    print(x)
    l2.config(text=result)


    

root = tk.Tk()
root.title("Currency Exchange Converter")
root.geometry("400x250")

l1 = tk.Label(root, text="Enter amount in USD")
l1.pack()

e = tk.Entry(root)
e.pack()
r = tk.StringVar()


rb1 = tk.Radiobutton(root, text="Euro", variable=r, value="Euro")
rb1.pack()
rb2 = tk.Radiobutton(root, text="CAD", variable=r, value="CAD")
rb2.pack()
rb3 = tk.Radiobutton(root, text=" AUD", variable=r, value="AUD")
rb3.pack()

b = tk.Button(root, text= "Ok" , command= on_click)
b.pack()
l2 = tk.Label(root)
l2.pack()
root.mainloop()
'''
#3
import tkinter as tk

def submit():
    selected = []
    if var1.get():
        selected.append("Vegetarian")
    if var2.get():
        selected.append("Gluten-Free")
    if var3.get():
        selected.append("Nut-Free")
    
    label.config(text=f"Selected: {', '.join(selected)}")

root = tk.Tk()

tk.Label(root, text="Select your dietary preferences:").pack()

var1 = tk.IntVar()
var2 = tk.IntVar()
var3 = tk.IntVar()

tk.Checkbutton(root, text="Vegetarian", variable=var1).pack()
tk.Checkbutton(root, text="Gluten-Free", variable=var2).pack()
tk.Checkbutton(root, text="Nut-Free", variable=var3).pack()

tk.Button(root, text="Submit", command=submit).pack()

label = tk.Label(root, text="")
label.pack()

root.mainloop()


#4
import tkinter as tk

def calculate():
        total = float(entry.get()) + var.get()
        label.config(text=total)
   
root = tk.Tk()

entry = tk.Entry(root)
entry.pack()

var = tk.IntVar(value=5)
tk.Radiobutton(root, text="Standard: $5.00", variable=var, value=5).pack()
tk.Radiobutton(root, text="Express: $15.00", variable=var, value=15).pack()
tk.Radiobutton(root, text="Overnight: $30.00", variable=var, value=30).pack()

tk.Button(root, text="Calculate Total", command=calculate).pack()

label = tk.Label(root, text="Final Total: $0.00", font=("", 10, "bold"))
label.pack()

root.mainloop()

#5
import tkinter as tk
from tkinter import messagebox

def generate_profile():
    try:
        weight_kg = float(entry.get()) * 0.453592
        child = tk.Toplevel(root)
        child.title("User Health Analytics")
        tk.Label(child, text=f"Profile Data Processed. Calculated Mass: {weight_kg:.2f} kg").pack()
    except ValueError:
        messagebox.showerror("Error", "Invalid input")

root = tk.Tk()
root.title("Fitness Intake Panel")

tk.Label(root, text="Enter Your Weight in Pounds (lbs):").pack()
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Generate Metric Profile", command=generate_profile).pack()

root.mainloop()

'''