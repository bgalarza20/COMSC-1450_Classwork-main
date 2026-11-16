import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Personal Health & Travel Assistant")
root.geometry("500x400")

status_label = tk.Label(root, text="Select an application from the top menu to begin", font=("Arial", 10, "italic"), anchor="w", padx=10, pady=5)
status_label.pack(side=tk.TOP, fill=tk.X)

fitness_page = tk.Frame(root)
flight_page = tk.Frame(root)
def show_page(frame_to_show):
    fitness_page.pack_forget()
    flight_page.pack_forget()
    frame_to_show.pack(fill="both", expand=True, padx= 20, pady= 20)
    if frame_to_show == fitness_page:
        status_label.config(text="Fitness Tracker Active")
    else:
        status_label.config(text="Flight Fare Estimator Active")

def reset_logs():
    with open("session_log.txt", "w") as f:
        pass
    status_label.config(text="System Activity Logs Reset Successfully!", fg="darkgreen") 


def log_workout():
    act = activity_entry.get().strip()
    dur = duration_entry.get().strip()
    if not act or not dur:
        messagebox.showwarning("Warning", "Please complete all fields.")
        return
    mins = float(duration_entry.get())
    intensity = intensity_var.get()
    if intensity == "Low":
        cals = mins * 5
    elif intensity == "Medium":
        cals = mins * 8
    else:
        cals = mins * 12
    result_label.config(text=f"Logged: {act} for {int(cals)} Calories!")
    with open("user_logs.txt", "a") as f:
        f.write(f"[FITNESS] Activity: {act} | Calories Burned: {int(cals)}\n")

def calculate_fare():
    base_val = price_entry.get().strip()
    if not base_val:
        messagebox.showwarning("Warning", "Base ticket price is required.")
        return
    try:
        base_price = float(base_val)
        total = base_price
        if baggage_var.get() == 1:
            total += 35.00
        if meal_var.get() == 1:
            total += 15.00
        if priority_var.get() == 1:
            total += 20.00
        flight_result_label.config(text=f"Total Fare: ${total:.2f}", fg="black")
        with open("user_logs.txt", "a") as f:
            f.write(f"[FLIGHT] Base: {base_price:.2f} | Total Fare: {total:.2f}\n")
    except ValueError:
        flight_result_label.config(text="Error: Please enter a numeric base price!", fg="red")



activity_label = tk.Label(fitness_page, text="Activity Name")
activity_label.grid(row=0, column=0, sticky="w", pady=5)

activity_entry = tk.Entry(fitness_page)
activity_entry.grid(row=0, column=1, pady=5)

duration_label = tk.Label(fitness_page, text="Duration (Minutes)")
duration_label.grid(row=1, column=0, sticky="w", pady=5)

duration_entry = tk.Entry(fitness_page)
duration_entry.grid(row=1, column=1, pady=5)

intensity_var = tk.StringVar(value="Low")

radio_low = tk.Radiobutton(fitness_page, text="Low", variable=intensity_var, value="Low")
radio_low.grid(row=2, column=0, sticky="w")

radio_med = tk.Radiobutton(fitness_page, text="Medium", variable=intensity_var, value="Medium")
radio_med.grid(row=2, column=1, sticky="w")

radio_high = tk.Radiobutton(fitness_page, text="High", variable=intensity_var, value="High")
radio_high.grid(row=2, column=2, sticky="w")

log_button = tk.Button(fitness_page, text="Log Workout", command=log_workout)
log_button.grid(row=3, column=0, columnspan=2, pady=10)

result_label = tk.Label(fitness_page, text="")
result_label.grid(row=4, column=0, columnspan=2, pady=5)

price_entry = tk.Entry(flight_page)
price_entry.grid(row=0, column=1, pady=5)

baggage_var = tk.IntVar()
meal_var = tk.IntVar()
priority_var = tk.IntVar()

check_baggage = tk.Checkbutton(flight_page, text="Checked Baggage ($35.00)", variable=baggage_var)
check_baggage.grid(row=1, column=0, columnspan=2, sticky="w")

check_meal = tk.Checkbutton(flight_page, text="In-Flight Meal ($15.00)", variable=meal_var)
check_meal.grid(row=2, column=0, columnspan=2, sticky="w")

check_priority = tk.Checkbutton(flight_page, text="Priority Boarding ($20.00)", variable=priority_var)
check_priority.grid(row=3, column=0, columnspan=2, sticky="w")

calc_button = tk.Button(flight_page, text="Calculate Total Fare", command=calculate_fare)
calc_button.grid(row=4, column=0, columnspan=2, pady=10)

flight_result_label = tk.Label(flight_page, text="", font=("Arial", 10, "bold"))
flight_result_label.grid(row=5, column=0, columnspan=2, pady=5)

menu_bar= tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="reset activity logs", command=reset_logs)
menu_bar.add_cascade(label="File", menu=file_menu)

app_menu= tk.Menu(menu_bar, tearoff=0)
app_menu.add_command(label="Fitness Tracker", command=lambda: show_page(fitness_page))
app_menu.add_command(label="Flight Fare Estimator", command=lambda: show_page(flight_page))
menu_bar.add_cascade(label="Applications", menu=app_menu)

root.config(menu=menu_bar)

show_page(fitness_page)
root.mainloop()