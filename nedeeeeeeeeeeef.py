import tkinter
from tkinter import messagebox

ADMIN_USERNAME = "raghad"
ADMIN_PASSWORD = "1234"


def open_admin():
    admin_window = tkinter.Toplevel(window)
    admin_window.title("Admin Login")
    admin_window.geometry("600x500")
    tkinter.Label(admin_window,text="Hello admin!",font=("Arial", 28, "bold")).pack(pady=40)

    tkinter.Label(admin_window, text="Username", font=("Arial", 14, "bold")).pack(pady=(10, 3))
    username_entry = tkinter.Entry(admin_window, font=("Arial", 14), width=25)
    username_entry.pack()

    tkinter.Label(admin_window, text="Password", font=("Arial", 14, "bold")).pack(pady=(12, 3))
    password_entry = tkinter.Entry(admin_window, font=("Arial", 14), width=25, show="*")
    password_entry.pack()

    def get_inputs():
        entered_username = username_entry.get()
        entered_password = password_entry.get()
        
        if not entered_username:
            messagebox.showwarning("Warning", "Please enter username")
            return
        if not entered_password:
            messagebox.showwarning("Warning", "Please enter password")
            return
        
        if entered_username == ADMIN_USERNAME and entered_password == ADMIN_PASSWORD:
            new_window = tkinter.Toplevel(window)
            new_window.title("Admin panel")
            new_window.geometry("600x500")
        else:
            messagebox.showwarning("Warning", "Incorrect Username or Password")

    tkinter.Button(admin_window,text="Submit",font=("Arial", 14, "bold"),width=15,bg="light blue",fg="white",command=get_inputs,).pack(pady=15)



def open_user():
    user_window = tkinter.Toplevel(window)
    user_window.title("User Panel")
    user_window.geometry("600x500")
    tkinter.Label(user_window,text="Hello Dear User!",font=("Arial", 28, "bold")).pack(pady=40)

    tkinter.Label(user_window, text="car plate", font=("Arial", 14, "bold")).pack(pady=(10, 3))
    plate_entry = tkinter.Entry(user_window, font=("Arial", 14), width=25)
    plate_entry.pack()

    def get_inputs():
        entered_plate = plate_entry.get().strip().upper()

        if not entered_plate:
            messagebox.showwarning("ERROR","Please enter car plate")

    tkinter.Button(user_window,text="Submit",font=("Arial", 14, "bold"),width=15,bg="pink",fg="white",command=get_inputs,).pack(pady=15)



window=tkinter.Tk()
window.title("stolen cars")
window.geometry("600x500")

tkinter.Label(window, text="Please Select Your Role", font=("Arial", 24, "bold")).pack(pady=50)

tkinter.Button(window, text="Admin",font=("Arial", 18, "bold"), width=20, height=2,
          bg="light blue", fg="white", command=open_admin).pack(pady=20)

tkinter.Button(window, text="User",font=("Arial", 18, "bold"), width=20, height=2,
          bg="pink", fg="white", command=open_user).pack(pady=5)

window.mainloop()




