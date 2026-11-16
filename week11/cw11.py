import tkinter as tk
def show_page(frame):
    home_page.pack_forget()
    course_page.pack_forget()
    registration_page.pack_forget()
    frame.pack(fill = "both", extend= True)
root=tk.Tk()
root.title("Window 1")
root.geometry("300x300")

main_menu = tk.Menu(root)
f1= tk.Menu(main_menu)
f1.add_command(label="open")
f1.add_command(label="save")
f1.add_separator()
f1.add_command(label="exit" , command=root.destroy)
main_menu.add_cascade(label="File", menu=f1)
root.config(menu=main_menu)

f2 = tk.Menu(main_menu)
f2.add_command(label="courses", command=lambda: show_page(course_page))
f2.add_command(label="edit")
main_menu.add_cascade(label="Edit", menu=f2)