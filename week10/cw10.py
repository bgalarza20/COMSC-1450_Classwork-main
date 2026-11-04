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
