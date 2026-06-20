import tkinter as tk
from tkinter import messagebox
from datetime import date
import calendar


def calculate_age():
    try:
        d = int(day_var.get())
        m = int(month_var.get())
        y = int(year_var.get())
        birth = date(y, m, d)
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numeric date values.")
        return
    except Exception:
        messagebox.showerror("Invalid date", "Please enter a valid date (e.g., 31 12 1990).")
        return

    today = date.today()
    if birth > today:
        messagebox.showerror("Invalid date", "Birth date is in the future.")
        return

    years = today.year - birth.year
    months = today.month - birth.month
    days = today.day - birth.day

    if days < 0:
        prev_month = today.month - 1 or 12
        prev_year = today.year if today.month != 1 else today.year - 1
        days_in_prev = calendar.monthrange(prev_year, prev_month)[1]
        days += days_in_prev
        months -= 1

    if months < 0:
        months += 12
        years -= 1

    result_var.set(f"{years} years, {months} months, {days} days")


def clear():
    day_var.set("")
    month_var.set("")
    year_var.set("")
    result_var.set("")


def on_enter(event=None):
    calculate_age()


def build_gui(root_window):
    root_window.title("Age Calculator")
    root_window.resizable(False, False)

    frm = tk.Frame(root_window, padx=12, pady=12)
    frm.pack()

    tk.Label(frm, text="Day").grid(row=0, column=0)
    tk.Label(frm, text="Month").grid(row=0, column=1)
    tk.Label(frm, text="Year").grid(row=0, column=2)

    tk.Entry(frm, width=6, textvariable=day_var).grid(row=1, column=0, padx=6)
    tk.Entry(frm, width=6, textvariable=month_var).grid(row=1, column=1, padx=6)
    tk.Entry(frm, width=8, textvariable=year_var).grid(row=1, column=2, padx=6)

    btn_calc = tk.Button(frm, text="Calculate Age", command=calculate_age)
    btn_calc.grid(row=2, column=0, columnspan=3, pady=(10, 0), sticky="ew")

    btn_clear = tk.Button(frm, text="Clear", command=clear)
    btn_clear.grid(row=3, column=0, columnspan=3, pady=(6, 0), sticky="ew")

    tk.Label(frm, textvariable=result_var, font=("Segoe UI", 18, "bold"), fg="blue").grid(row=4, column=0, columnspan=3, pady=(10, 0))

    root_window.bind('<Return>', on_enter)


if __name__ == '__main__':
    root = tk.Tk()

    day_var = tk.StringVar()
    month_var = tk.StringVar()
    year_var = tk.StringVar()
    result_var = tk.StringVar()

    build_gui(root)
    root.mainloop()
