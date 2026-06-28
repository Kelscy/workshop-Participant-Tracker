from tkinter import *
from tkinter import messagebox

participants = []

# ---------------- LOGIN ---------------- #
def check_login():
    if user_entry.get() == "admin" and pass_entry.get() == "1234":
        login_window.destroy()
        open_main()
    else:
        messagebox.showerror("Error", "Invalid Login!")

login_window = Tk()
login_window.title("Login")
login_window.geometry("300x250")
login_window.configure(bg="#5dade2")

Label(login_window, text="LOGIN", font=("Arial", 18, "bold"),
      bg="#5dade2", fg="white").pack(pady=15)

Label(login_window, text="Username", bg="#5dade2").pack()
user_entry = Entry(login_window, width=25)
user_entry.pack(pady=5)

Label(login_window, text="Password", bg="#5dade2").pack()
pass_entry = Entry(login_window, show="*", width=25)
pass_entry.pack(pady=5)

Button(login_window, text="Login", width=15,
       bg="green", fg="white", command=check_login).pack(pady=15)

# ---------------- MAIN UI ---------------- #
def open_main():
    global root, name_entry, workshop_entry, status_var
    global listbox, search_entry, result_label

    root = Tk()
    root.title("Workshop Tracker")
    root.geometry("700x600")
    root.configure(bg="#ebf5fb")

    # Title
    Label(root, text="Workshop Participant Tracker",
          font=("Arial", 18, "bold"),
          bg="#ebf5fb", fg="#2e86c1").pack(pady=10)

    # Frame for inputs (Tablet style)
    input_frame = Frame(root, bg="#d6eaf8", bd=2, relief=RIDGE)
    input_frame.pack(pady=10, padx=20, fill="x")

    Label(input_frame, text="Name", bg="#d6eaf8").grid(row=0, column=0, padx=10, pady=5)
    name_entry = Entry(input_frame, width=30)
    name_entry.grid(row=0, column=1, padx=10)

    Label(input_frame, text="Workshop", bg="#d6eaf8").grid(row=1, column=0, padx=10, pady=5)
    workshop_entry = Entry(input_frame, width=30)
    workshop_entry.grid(row=1, column=1, padx=10)

    status_var = StringVar(value="Present")
    Radiobutton(input_frame, text="Participated", variable=status_var,
                value="Present", bg="#d6eaf8").grid(row=2, column=0, pady=5)
    Radiobutton(input_frame, text="Not Participated", variable=status_var,
                value="Absent", bg="#d6eaf8").grid(row=2, column=1)

    # ---------------- FUNCTIONS ---------------- #
    def add_data():
        name = name_entry.get().strip()
        workshop = workshop_entry.get().strip()
        status = status_var.get()

        if name == "" or workshop == "":
            messagebox.showwarning("Error", "Enter all fields!")
            return

        data = f"{name} - {workshop} - {status}"
        participants.append(data)
        listbox.insert(END, data)

        with open("participants.txt", "a") as file:
            file.write(data + "\n")

        name_entry.delete(0, END)
        workshop_entry.delete(0, END)

    def load_data():
        listbox.delete(0, END)
        participants.clear()

        try:
            with open("participants.txt", "r") as file:
                for line in file:
                    data = line.strip()
                    participants.append(data)
                    listbox.insert(END, data)
        except FileNotFoundError:
            messagebox.showinfo("Info", "No data found!")

    def delete_data():
        selected = listbox.curselection()
        if selected:
            index = selected[0]
            listbox.delete(index)
            participants.pop(index)

            with open("participants.txt", "w") as file:
                for p in participants:
                    file.write(p + "\n")
        else:
            messagebox.showwarning("Warning", "Select a record!")

    def search_data():
        keyword = search_entry.get().lower()
        listbox.delete(0, END)

        for p in participants:
            if keyword in p.lower():
                listbox.insert(END, p)

    def show_count():
        present = sum(1 for p in participants if "Present" in p)
        absent = len(participants) - present

        result_label.config(
            text=f"Participated: {present} | Not Participated: {absent}"
        )

    # ---------------- BUTTONS (Tablet style big buttons) ---------------- #
    btn_frame = Frame(root, bg="#ebf5fb")
    btn_frame.pack(pady=10)

    Button(btn_frame, text="Add", width=12, height=2,
           bg="#3498db", fg="white", command=add_data).grid(row=0, column=0, padx=10)

    Button(btn_frame, text="Load", width=12, height=2,
           bg="#2ecc71", fg="white", command=load_data).grid(row=0, column=1, padx=10)

    Button(btn_frame, text="Delete", width=12, height=2,
           bg="#e74c3c", fg="white", command=delete_data).grid(row=0, column=2, padx=10)

    Button(btn_frame, text="Count", width=12, height=2,
           bg="#9b59b6", fg="white", command=show_count).grid(row=0, column=3, padx=10)

    # Search
    search_entry = Entry(root, width=40)
    search_entry.pack(pady=5)

    Button(root, text="Search", width=15,
           bg="#f39c12", fg="white", command=search_data).pack()

    # Listbox
    listbox = Listbox(root, width=80, height=10, font=("Arial", 11))
    listbox.pack(pady=10)

    # Result
    result_label = Label(root, text="", bg="#ebf5fb",
                         fg="#1b4f72", font=("Arial", 12))
    result_label.pack()

    root.mainloop()


login_window.mainloop()