import tkinter as tk
from tkinter import messagebox
import json
from datetime import date

FILE_NAME = "expenses.json"


def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


expenses = load_expenses()


def add_expense():
    name = name_entry.get()
    amount = amount_entry.get()
    category = category_entry.get()

    if name == "" or amount == "" or category == "":
        messagebox.showwarning(
            "Missing Information",
            "Please fill all fields."
        )
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror(
            "Invalid Amount",
            "Please enter a valid amount."
        )
        return

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "date": str(date.today())
    }

    expenses.append(expense)
    save_expenses()

    messagebox.showinfo(
        "Success",
        "Expense added successfully!"
    )

    name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)

    show_expenses()


def show_expenses():
    expense_list.delete(0, tk.END)

    if len(expenses) == 0:
        expense_list.insert(tk.END, "No expenses found.")
        return

    for i, expense in enumerate(expenses, start=1):

        text = (
            f"{i}. "
            f"{expense['date']} | "
            f"{expense['name']} | "
            f"₹{expense['amount']} | "
            f"{expense['category']}"
        )

        expense_list.insert(tk.END, text)


def show_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    messagebox.showinfo(
        "Total Expenses",
        f"Your total expenses are ₹{total:.2f}"
    )


def delete_expense():
    selected = expense_list.curselection()

    if not selected:
        messagebox.showwarning(
            "Select Expense",
            "Please select an expense to delete."
        )
        return

    index = selected[0]

    if index >= len(expenses):
        return

    deleted = expenses.pop(index)

    save_expenses()
    show_expenses()

    messagebox.showinfo(
        "Deleted",
        f"{deleted['name']} deleted successfully."
    )


# Main Window
window = tk.Tk()

window.title("Expense Tracker")
window.geometry("700x600")


# Title
title_label = tk.Label(
    window,
    text="EXPENSE TRACKER",
    font=("Arial", 24, "bold")
)

title_label.pack(pady=20)


# Name
tk.Label(
    window,
    text="Expense Name"
).pack()

name_entry = tk.Entry(
    window,
    width=40
)

name_entry.pack(pady=5)


# Amount
tk.Label(
    window,
    text="Amount"
).pack()

amount_entry = tk.Entry(
    window,
    width=40
)

amount_entry.pack(pady=5)


# Category
tk.Label(
    window,
    text="Category"
).pack()

category_entry = tk.Entry(
    window,
    width=40
)

category_entry.pack(pady=5)


# Buttons
tk.Button(
    window,
    text="Add Expense",
    command=add_expense,
    width=20
).pack(pady=10)


tk.Button(
    window,
    text="View Expenses",
    command=show_expenses,
    width=20
).pack(pady=5)


tk.Button(
    window,
    text="Total Expenses",
    command=show_total,
    width=20
).pack(pady=5)


tk.Button(
    window,
    text="Delete Selected",
    command=delete_expense,
    width=20
).pack(pady=5)


# Expense List
tk.Label(
    window,
    text="Your Expenses",
    font=("Arial", 14, "bold")
).pack(pady=10)


expense_list = tk.Listbox(
    window,
    width=85,
    height=12
)

expense_list.pack(pady=10)


show_expenses()

window.mainloop()