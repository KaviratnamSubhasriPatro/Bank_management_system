import tkinter as tk
from tkinter import messagebox
import pickle
import os
import pathlib

class Account:
    def __init__(self, accNo=0, name='', acc_type='', deposit=0):
        self.accNo = accNo
        self.name = name
        self.type = acc_type
        self.deposit = deposit

def write_accounts_file(account):
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open('accounts.data', 'rb') as infile:
            oldlist = pickle.load(infile)
        oldlist.append(account)
        os.remove('accounts.data')
    else:
        oldlist = [account]
    with open('newaccounts.data', 'wb') as outfile:
        pickle.dump(oldlist, outfile)
    os.rename('newaccounts.data', 'accounts.data')

def create_account_window():
    def submit_account():
        try:
            acc_no = int(entry_acc_no.get())
            name = entry_name.get()
            acc_type = var_acc_type.get()
            deposit = int(entry_deposit.get())
            if (acc_type == 'S' and deposit < 500) or (acc_type == 'C' and deposit < 1000):
                messagebox.showerror("Error", "Minimum deposit not met!")
            else:
                account = Account(acc_no, name, acc_type, deposit)
                write_accounts_file(account)
                messagebox.showinfo("Success", "Account Created Successfully!")
                create_account.destroy()
        except ValueError:
            messagebox.showerror("Error", "Invalid Input! Please try again.")

    create_account = tk.Toplevel()
    create_account.title("Create New Account")
    tk.Label(create_account, text="Account No:").grid(row=0, column=0)
    entry_acc_no = tk.Entry(create_account)
    entry_acc_no.grid(row=0, column=1)

    tk.Label(create_account, text="Name:").grid(row=1, column=0)
    entry_name = tk.Entry(create_account)
    entry_name.grid(row=1, column=1)

    tk.Label(create_account, text="Account Type (S/C):").grid(row=2, column=0)
    var_acc_type = tk.StringVar(value="S")
    tk.Entry(create_account, textvariable=var_acc_type).grid(row=2, column=1)

    tk.Label(create_account, text="Initial Deposit:").grid(row=3, column=0)
    entry_deposit = tk.Entry(create_account)
    entry_deposit.grid(row=3, column=1)

    tk.Button(create_account, text="Submit", command=submit_account).grid(row=4, column=1)

def deposit_or_withdraw_window(is_deposit=True):
    def submit_transaction():
        try:
            acc_no = int(entry_acc_no.get())
            amount = int(entry_amount.get())
            file = pathlib.Path("accounts.data")
            if file.exists():
                with open('accounts.data', 'rb') as infile:
                    accounts = pickle.load(infile)
                found = False
                for account in accounts:
                    if account.accNo == acc_no:
                        if is_deposit:
                            account.deposit += amount
                            messagebox.showinfo("Success", "Amount Deposited Successfully!")
                        else:
                            if account.deposit >= amount:
                                account.deposit -= amount
                                messagebox.showinfo("Success", "Amount Withdrawn Successfully!")
                            else:
                                messagebox.showerror("Error", "Insufficient Balance!")
                        found = True
                        break
                if not found:
                    messagebox.showerror("Error", "Account Not Found!")
                os.remove('accounts.data')
                with open('newaccounts.data', 'wb') as outfile:
                    pickle.dump(accounts, outfile)
                os.rename('newaccounts.data', 'accounts.data')
            else:
                messagebox.showerror("Error", "No accounts found!")
        except ValueError:
            messagebox.showerror("Error", "Invalid Input! Please try again.")
        transaction_window.destroy()

    transaction_window = tk.Toplevel()
    transaction_window.title("Deposit" if is_deposit else "Withdraw")
    tk.Label(transaction_window, text="Account No:").grid(row=0, column=0)
    entry_acc_no = tk.Entry(transaction_window)
    entry_acc_no.grid(row=0, column=1)

    tk.Label(transaction_window, text="Amount:").grid(row=1, column=0)
    entry_amount = tk.Entry(transaction_window)
    entry_amount.grid(row=1, column=1)

    tk.Button(transaction_window, text="Submit", command=submit_transaction).grid(row=2, column=1)

def balance_enquiry_window():
    def check_balance():
        try:
            acc_no = int(entry_acc_no.get())
            file = pathlib.Path("accounts.data")
            if file.exists():
                with open('accounts.data', 'rb') as infile:
                    accounts = pickle.load(infile)
                for account in accounts:
                    if account.accNo == acc_no:
                        messagebox.showinfo("Balance", f"Your balance is: {account.deposit}")
                        return
                messagebox.showerror("Error", "Account Not Found!")
            else:
                messagebox.showerror("Error", "No accounts found!")
        except ValueError:
            messagebox.showerror("Error", "Invalid Input! Please try again.")

    balance_window = tk.Toplevel()
    balance_window.title("Balance Enquiry")
    tk.Label(balance_window, text="Account No:").grid(row=0, column=0)
    entry_acc_no = tk.Entry(balance_window)
    entry_acc_no.grid(row=0, column=1)
    tk.Button(balance_window, text="Check Balance", command=check_balance).grid(row=1, column=1)

def display_all_accounts():
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open('accounts.data', 'rb') as infile:
            accounts = pickle.load(infile)
        all_accounts = "\n".join(
            [f"Account No: {acc.accNo}, Name: {acc.name}, Type: {acc.type}, Balance: {acc.deposit}" for acc in accounts])
        messagebox.showinfo("All Accounts", all_accounts)
    else:
        messagebox.showerror("Error", "No accounts found.")

def delete_account_window():
    def submit_delete():
        try:
            acc_no = int(entry_acc_no.get())
            file = pathlib.Path("accounts.data")
            if file.exists():
                with open('accounts.data', 'rb') as infile:
                    accounts = pickle.load(infile)
                new_accounts = [acc for acc in accounts if acc.accNo != acc_no]
                if len(new_accounts) == len(accounts):
                    messagebox.showerror("Error", "Account Not Found!")
                else:
                    os.remove('accounts.data')
                    with open('newaccounts.data', 'wb') as outfile:
                        pickle.dump(new_accounts, outfile)
                    os.rename('newaccounts.data', 'accounts.data')
                    messagebox.showinfo("Success", "Account Deleted Successfully!")
            else:
                messagebox.showerror("Error", "No accounts found!")
        except ValueError:
            messagebox.showerror("Error", "Invalid Input! Please try again.")
        delete_account.destroy()

    delete_account = tk.Toplevel()
    delete_account.title("Delete Account")
    tk.Label(delete_account, text="Account No:").grid(row=0, column=0)
    entry_acc_no = tk.Entry(delete_account)
    entry_acc_no.grid(row=0, column=1)
    tk.Button(delete_account, text="Submit", command=submit_delete).grid(row=1, column=1)

def modify_account_window():
    def submit_modify():
        try:
            acc_no = int(entry_acc_no.get())
            file = pathlib.Path("accounts.data")
            if file.exists():
                with open('accounts.data', 'rb') as infile:
                    accounts = pickle.load(infile)
                for account in accounts:
                    if account.accNo == acc_no:
                        account.name = entry_name.get()
                        account.type = entry_acc_type.get()
                        account.deposit = int(entry_deposit.get())
                        break
                else:
                    messagebox.showerror("Error", "Account Not Found!")
                    return
                os.remove('accounts.data')
                with open('newaccounts.data', 'wb') as outfile:
                    pickle.dump(accounts, outfile)
                os.rename('newaccounts.data', 'accounts.data')
                messagebox.showinfo("Success", "Account Modified Successfully!")
            else:
                messagebox.showerror("Error", "No accounts found!")
        except ValueError:
            messagebox.showerror("Error", "Invalid Input! Please try again.")

    modify_account = tk.Toplevel()
    modify_account.title("Modify Account")
    tk.Label(modify_account, text="Account No:").grid(row=0, column=0)
    entry_acc_no = tk.Entry(modify_account)
    entry_acc_no.grid(row=0, column=1)

    tk.Label(modify_account, text="New Name:").grid(row=1, column=0)
    entry_name = tk.Entry(modify_account)
    entry_name.grid(row=1, column=1)

    tk.Label(modify_account, text="New Account Type:").grid(row=2, column=0)
    entry_acc_type = tk.Entry(modify_account)
    entry_acc_type.grid(row=2, column=1)

    tk.Label(modify_account, text="New Deposit:").grid(row=3, column=0)
    entry_deposit = tk.Entry(modify_account)
    entry_deposit.grid(row=3, column=1)

    tk.Button(modify_account, text="Submit", command=submit_modify).grid(row=4, column=1)

# Main GUI
root = tk.Tk()
root.configure(bg="lightgray")
root.title("Bank Management System")

tk.Label(root, text="Bank Management System", font=("Arial", 20)).pack(pady=10)
tk.Button(root, text="New Account", command=create_account_window).pack(pady=5)
tk.Button(root, text="Deposit Amount", command=lambda: deposit_or_withdraw_window(is_deposit=True)).pack(pady=5)
tk.Button(root, text="Withdraw Amount", command=lambda: deposit_or_withdraw_window(is_deposit=False)).pack(pady=5)
tk.Button(root, text="Balance Enquiry", command=balance_enquiry_window).pack(pady=5)
tk.Button(root, text="All Account Holder List", command=display_all_accounts).pack(pady=5)
tk.Button(root, text="Close An Account", command=delete_account_window).pack(pady=5)
tk.Button(root, text="Modify An Account", command=modify_account_window).pack(pady=5)
tk.Button(root, text="Exit", command=root.quit).pack(pady=5)

root.mainloop()
