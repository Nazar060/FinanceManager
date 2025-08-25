import tkinter as tk
from tkinter import simpledialog, messagebox
import csv
from datetime import datetime
import os

class FinanceManager(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Finance manager") # Set the window title
        self.geometry("500x500") #Set the window size
 #Variable to store the string inside the Entry widget
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()

        self.create_widgets() # create a widget
        self.check_csv() #checs the csv

    def check_csv(self):
        # Check if the 'user.csv' file exists and has all necessary information
        try:
            with open("user.csv", "r", newline="") as csvfile:
                reader = csv.DictReader(csvfile)
                if 'goal' not in reader.fieldnames:# Check if 'goal' column is missing
                    self.update_csv_structure(reader.fieldnames)
        except FileNotFoundError: # If file does not exist, create it with all necessary columns
            with open("user.csv", "w", newline="") as csvfile:
                fieldnames = ["username", "password", "balance", "transactions", "goal"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()

    def update_csv_structure(self, fieldnames):
        fieldnames.append('goal')  # Add goal column
        # Read existing data, write back with new column
        rows = []
        with open("user.csv", "r", newline="") as csvfile:
            reader = csv.DictReader(csvfile, fieldnames=fieldnames[:-1])
            for row in reader:
                if row['username'] != 'username':  # Skip header if it exists
                    row['goal'] = '0'  # Default goal to 0
                    rows.append(row)
        with open("user.csv", "w", newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def create_widgets(self):
        # Widgets for the main login screen
        welcome_label = tk.Label(self, text="Welcome to Finance Manager!", font=("Arial", 20))
        welcome_label.pack(pady=20)

        login_frame = tk.Frame(self)
        login_frame.pack()

        username_label = tk.Label(login_frame, text="Username:")
        username_label.grid(row=0, column=0, padx=(20, 0), pady=(0, 5))
        username_entry = tk.Entry(login_frame, textvariable=self.username_var)
        username_entry.grid(row=0, column=1, padx=(0, 20), pady=(0, 5))

        password_label = tk.Label(login_frame, text="Password:")
        password_label.grid(row=1, column=0, padx=(20, 0), pady=(5, 5))
        password_entry = tk.Entry(login_frame, textvariable=self.password_var, show="*")
        password_entry.grid(row=1, column=1, padx=(0, 20), pady=(5, 5))

        login_button = tk.Button(login_frame, text="Login", command=self.login)
        login_button.grid(row=2, column=1, pady=(5, 20))

        register_button = tk.Button(login_frame, text="Register", command=self.register_user)
        register_button.grid(row=3, column=1, pady=(5, 20))

    def login(self):
        # Handles user login
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return

        with open("user.csv", "r") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                if row["username"].strip() == username:
                    if row["password"].strip() == password:
                        self.withdraw()  # Withdraw or hide the login window
                        self.main_app = MainApp(username, self)  # Open the main application window
                        self.main_app.mainloop()
                        return
                    else:
                        messagebox.showerror("Error", "Invalid password")
                        return

        messagebox.showerror("Error", "Invalid username")

    def register_user(self):
        # Handles new user registration
        register_window = tk.Toplevel(self)
        register_window.title("Register")
#Variable to store the string inside the Entry widget
        username_var = tk.StringVar()
        password_var = tk.StringVar()
        confirm_password_var = tk.StringVar()

        def register():
            username = username_var.get().strip()
            password = password_var.get().strip()
            confirm_password = confirm_password_var.get().strip()

            if not username or not password or not confirm_password:
                messagebox.showerror("Error", "Please fill all fields")
                return

            if password != confirm_password:
                messagebox.showerror("Error", "Passwords do not match")
                return

            with open("user.csv", "r") as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    if row["username"].strip() == username:
                        messagebox.showerror("Error", "Username already exists")
                        return

            with open("user.csv", "a", newline="") as csvfile:
                fieldnames = ["username", "password", "balance", "transactions", "goal"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writerow({"username": username, "password": password, "balance": 0, "transactions": "", "goal": 0})

            messagebox.showinfo("Success", f"User {username} registered successfully!")
            register_window.destroy()
# Registration form layout
        register_frame = tk.Frame(register_window)
        register_frame.pack(padx=20, pady=20)

        username_label = tk.Label(register_frame, text="Username:")
        username_label.grid(row=0, column=0, padx=(0, 10), pady=(0, 5))
        username_entry = tk.Entry(register_frame, textvariable=username_var)
        username_entry.grid(row=0, column=1, padx=(0, 10), pady=(0, 5))

        password_label = tk.Label(register_frame, text="Password:")
        password_label.grid(row=1, column=0, padx=(0, 10), pady=(5, 5))
        password_entry = tk.Entry(register_frame, textvariable=password_var, show="*")
        password_entry.grid(row=1, column=1, padx=(0, 10), pady=(5, 5))

        confirm_password_label = tk.Label(register_frame, text="Confirm Password:")
        confirm_password_label.grid(row=2, column=0, padx=(0, 10), pady=(5, 5))
        confirm_password_entry = tk.Entry(register_frame, textvariable=confirm_password_var, show="*")
        confirm_password_entry.grid(row=2, column=1, padx=(0, 10), pady=(5, 5))

        register_button = tk.Button(register_frame, text="Register", command=register)
        register_button.grid(row=3, column=1, pady=(10, 20))

class MainApp(tk.Tk):
    def __init__(self, username, login_window):
        super().__init__()

        self.title("Finance Manager - Main Menu")
        self.geometry("500x500")

        self.username = username
        self.login_window = login_window

        self.create_widgets()

    def create_widgets(self):
        # Main application window widgets for various features
        add_income_button = tk.Button(self, text="Add Income", command=self.add_income)
        add_income_button.pack(pady=20)

        add_expense_button = tk.Button(self, text="Add Expense", command=self.add_expense)
        add_expense_button.pack(pady=20)

        view_balance_button = tk.Button(self, text="View Balance", command=self.view_balance)
        view_balance_button.pack(pady=20)

        view_transactions_button = tk.Button(self, text="View Transactions", command=self.view_transactions)
        view_transactions_button.pack(pady=20)

        set_savings_goal_button = tk.Button(self, text="Set Savings Goal", command=self.set_savings_goal)
        set_savings_goal_button.pack(pady=20)

        logout_button = tk.Button(self, text="Log Out", command=self.logout)
        logout_button.pack(pady=20)

    def add_income(self):
        # Dialog to add income
        income_amount = simpledialog.askfloat("Add Income", "Enter income amount:", parent=self)
        if income_amount is not None:
            self.update_balance(income_amount)

    def add_expense(self):
        # Dialog to add expenses
        expense_description = simpledialog.askstring("Add Expense", "Enter expense description:", parent=self)
        expense_amount = simpledialog.askfloat("Add Expense", "Enter expense amount:", parent=self)
        if expense_description and expense_amount is not None:
            self.update_balance(-expense_amount, expense_description)

    def update_balance(self, amount, description=None):
        # Update the balance and transactions in the user.csv file
        with open("user.csv", "r") as csvfile:
            reader = csv.DictReader(csvfile)
            rows = list(reader)
            transaction_type = "Income" if amount >= 0 else "Expense"
            for row in rows:
                if row["username"] == self.username:
                    balance = float(row["balance"])
                    balance += amount
                    row["balance"] = str(balance)
                    if description:
                        row["transactions"] += f"{transaction_type}: {amount} for {description} ({datetime.now().strftime('%Y-%m-%d')}); "
                    else:
                        row["transactions"] += f"{transaction_type}: {amount} ({datetime.now().strftime('%Y-%m-%d')}); "
                    # Check if goal is reached and make impossible to reach 0
                    if float(row["balance"]) >= float(row["goal"]) and float(row["goal"]) != 0:
                        messagebox.showinfo("Goal Reached", "Congratulations! Your savings goal has been reached!")
                    break
        with open("user.csv", "w", newline="") as csvfile:
            fieldnames = ["username", "password", "balance", "transactions", "goal"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def view_balance(self):
        # Display the current balance from the CSV file
        with open("user.csv", "r") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                if row["username"] == self.username:
                    messagebox.showinfo("Balance", f"Current balance: ${row['balance']}")
                    break

    def view_transactions(self):
         # Display all transactions recorded for the user
        with open("user.csv", "r") as csvfile:
            reader = csv.DictReader(csvfile)
            transactions = ""
            for row in reader:
                if row["username"] == self.username:
                    transactions = row["transactions"]
                    break
            messagebox.showinfo("Transactions", "Transactions:\n" + transactions)

    def set_savings_goal(self):
        # Dialog to set a savings goal
        goal = simpledialog.askfloat("Set Savings Goal", "Enter your savings goal:", parent=self)
        if goal is not None:
            with open("user.csv", "r") as csvfile:
                reader = csv.DictReader(csvfile)
                rows = list(reader)
                for row in rows:
                    if row["username"] == self.username:
                        row["goal"] = str(goal)
                        break
            with open("user.csv", "w", newline="") as csvfile:
                fieldnames = ["username", "password", "balance", "transactions", "goal"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows)
            messagebox.showinfo("Success", "Savings goal set successfully!")

    def logout(self):
        # Log out from the application and show the login window again
        self.destroy()
        self.login_window.deiconify()

if __name__ == "__main__":
    app = FinanceManager()
    app.mainloop()
