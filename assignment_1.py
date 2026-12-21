
import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()

root.title("My App")
root.geometry("450x650")
root.configure(bg="#eef3f8")

title = tk.Label(root, text="Welcome to Edge !",
                 font=("times new roman", 20, "bold"),
                 bg="#bec7cf", fg="#1a61b9")
title.pack(pady=10)

username_label = tk.Label(root, text="Username", bg="#1BCF36")
username_label.pack()

username = tk.Entry(root, width=35)
username.pack(pady=5)

password_label = tk.Label(root, text="Password", bg="#d32c13")
password_label.pack()

password = tk.Entry(root, width=35, show="#")
password.pack(pady=5)

remember_var = tk.BooleanVar()

remember = tk.Checkbutton(root, text="Remember Me !",
                          variable=remember_var, bg="#190fdd")
remember.pack(pady=5)

account_label = tk.Label(root, text="Account Type", bg="#eef3f8")
account_label.pack()

account_var = tk.StringVar(value="Student")

tk.Radiobutton(root, text="Student", variable=account_var,
               value="Student", bg="#eef3f8").pack()

tk.Radiobutton(root, text="Teacher", variable=account_var,
               value="Teacher", bg="#eef3f8").pack()

country_label = tk.Label(root, text="Select Country", bg="#eef3f8")
country_label.pack(pady=5)

country = ttk.Combobox(root,
                       values=["Pakistan", "India", "USA", "UK", "turkey"],
                       state="readonly")
country.pack()

country.set("Pakistan")

age_label = tk.Label(root, text="Select Age", bg="#eef3f8")
age_label.pack(pady=5)

age = tk.Spinbox(root, from_=18, to=60, width=10)
age.pack()

description_label = tk.Label(root, text="Description", bg="#eef3f8")
description_label.pack(pady=5)

description = tk.Text(root, width=35, height=3)
description.pack()

experience_label = tk.Label(root, text="Experience Level", bg="#eef3f8")
experience_label.pack(pady=5)

experience = tk.Scale(root, from_=1, to=10,
                      orient="horizontal", bg="#eef3f8")
experience.pack()

interest_label = tk.Label(root, text="Select Interests", bg="#eef3f8")
interest_label.pack(pady=5)

interests = tk.Listbox(root, height=3, selectmode=tk.MULTIPLE)
interests.insert(1, "Programming")
interests.insert(2, "Web Development")
interests.insert(3, "Artificial Intelligence")
interests.pack()

def signin():
    if username.get() and password.get():
        messagebox.showinfo("Sign In", "Welcome " + username.get())
    else:
        messagebox.showwarning("Error", "Enter username and password")

def signup():
    messagebox.showinfo("Sign Up", "Registration button clicked")

def clear():
    username.delete(0, tk.END)
    password.delete(0, tk.END)
    description.delete("1.0", tk.END)

button_frame = tk.Frame(root, bg="#e67c13")
button_frame.pack(pady=16)

signin_button = tk.Button(button_frame, text="Sign In",
                          command=signin, width=12)
signin_button.pack(side="left", padx=5)

signup_button = tk.Button(button_frame, text="Sign Up",
                          command=signup, width=12)
signup_button.pack(side="left", padx=5)

clear_button = tk.Button(button_frame, text="Clear",
                         command=clear, width=12)
clear_button.pack(side="left", padx=5)

root.mainloop()
