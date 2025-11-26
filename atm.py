import tkinter as tk
from tkinter import messagebox

# --- DATA & CONFIG ---
correct_pin = "1234"
balance = 5000
attempts = 0
max_attempts = 3

# --- FUNCTIONS ---

def check_pin():
    """Checks if the PIN entered is correct."""
    global attempts
    entered_pin = pin_entry.get()

    if entered_pin == correct_pin:
        # Success! Hide login, show bank
        login_frame.pack_forget() # Hides the login screen
        bank_frame.pack()         # Shows the banking screen
        pin_entry.delete(0, tk.END) # Clear the pin field for safety
        status_label.config(text=f"Welcome! Balance: ${balance}", fg="blue")
    else:
        # Fail logic
        attempts += 1
        remaining = max_attempts - attempts
        if remaining > 0:
            login_status_label.config(text=f"Wrong PIN! Attempts left: {remaining}", fg="red")
            pin_entry.delete(0, tk.END)
        else:
            messagebox.showerror("BLOCKED", "Account blocked due to 3 failed attempts.")
            root.destroy() # Closes the app

def logout():
    """Returns to the login screen."""
    bank_frame.pack_forget()
    login_frame.pack()
    amount_entry.delete(0, tk.END)
    login_status_label.config(text="Enter PIN to Login", fg="black")

def update_display():
    balance_label.config(text=f"Balance: ${balance}")
    status_label.config(text="Transaction Complete", fg="green")

def deposit():
    global balance
    try:
        val = int(amount_entry.get())
        if val > 0:
            balance += val
            update_display()
            amount_entry.delete(0, tk.END)
        else:
            status_label.config(text="Enter positive amount", fg="red")
    except ValueError:
        status_label.config(text="Numbers only please", fg="red")

def withdraw():
    global balance
    try:
        val = int(amount_entry.get())
        if val > balance:
            status_label.config(text="Insufficient Funds", fg="red")
        elif val <= 0:
            status_label.config(text="Enter positive amount", fg="red")
        else:
            balance -= val
            update_display()
            amount_entry.delete(0, tk.END)
    except ValueError:
        status_label.config(text="Numbers only please", fg="red")

# --- UI SETUP ---
root = tk.Tk()
root.geometry("300x400")
root.title("Secure ATM")

# === FRAME 1: LOGIN SCREEN ===
login_frame = tk.Frame(root)

tk.Label(login_frame, text="SECURE LOGIN", font=("Arial", 16, "bold")).pack(pady=20)
tk.Label(login_frame, text="Enter PIN:", font=("Arial", 12)).pack()

# show="*" hides the numbers (makes them asterisks)
pin_entry = tk.Entry(login_frame, show="*", font=("Arial", 14), justify="center") 
pin_entry.pack(pady=5)

login_btn = tk.Button(login_frame, text="Login", bg="lightblue", command=check_pin)
login_btn.pack(pady=10)

login_status_label = tk.Label(login_frame, text="", font=("Arial", 10))
login_status_label.pack(pady=10)

login_frame.pack() # Show this frame first!


# === FRAME 2: BANKING SCREEN (Hidden initially) ===
bank_frame = tk.Frame(root)

tk.Label(bank_frame, text="Main Menu", font=("Arial", 16, "bold")).pack(pady=10)
balance_label = tk.Label(bank_frame, text=f"Balance: ${balance}", font=("Arial", 14))
balance_label.pack(pady=10)

amount_entry = tk.Entry(bank_frame, font=("Arial", 14))
amount_entry.pack(pady=5)

tk.Button(bank_frame, text="Deposit", bg="lightgreen", width=15, command=deposit).pack(pady=5)
tk.Button(bank_frame, text="Withdraw", bg="salmon", width=15, command=withdraw).pack(pady=5)
tk.Button(bank_frame, text="Logout", width=15, command=logout).pack(pady=20)

status_label = tk.Label(bank_frame, text="Enter amount above", fg="grey")
status_label.pack()


# Start the App
root.mainloop()