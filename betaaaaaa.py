import tkinter
from tkinter import messagebox

ADMIN_USERNAME = "raghad"
ADMIN_PASSWORD = "123"

BG_MAIN = "#1e1e2e"
BG_CARD = "#313244"
BG_INPUT = "#f5f5f5"
FG_TEXT = "#cdd6f4"
FG_MUTED = "#bac2de"
FG_DARK = "#11111b"
ACCENT_BLUE = "#89b4fa"
ACCENT_BLUE_HOVER = "#74c7ec"
ACCENT_GREEN = "#a6e3a1"
ACCENT_RED = "#f38ba8"


def open_admin():
    admin_window = tkinter.Toplevel(window)
    admin_window.title("Admin Login")
    admin_window.geometry("600x500")
    admin_window.configure(bg=BG_MAIN)
    
    card = tkinter.Frame(admin_window, bg=BG_CARD, padx=35, pady=30, relief="ridge", bd=2)
    card.pack(expand=True)

    tkinter.Label(card,text="Hello admin!",font=("Arial", 28, "bold"),bg=BG_CARD,fg=FG_TEXT).pack(pady=30)
    tkinter.Label(card, text="Username", font=("Arial", 14, "bold"),bg=BG_CARD,fg=FG_TEXT).pack(pady=(10, 3))
    username_entry = tkinter.Entry(card, font=("Arial", 14), width=25)
    username_entry.pack()

    tkinter.Label(card, text="Password", font=("Arial", 14, "bold"),bg=BG_CARD,fg=FG_TEXT).pack(pady=(12, 3))
    password_entry = tkinter.Entry(card, font=("Arial", 14), width=25, show="*")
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

    tkinter.Button(card,text="Submit",font=("Arial", 14, "bold")
    ,width=15,bg=ACCENT_BLUE,fg=FG_DARK,activebackground=ACCENT_BLUE_HOVER,cursor="hand2",command=get_inputs,).pack(pady=15)



def open_user():
    user_window = tkinter.Toplevel(window)
    user_window.title("User Panel")
    user_window.geometry("600x500")
    user_window.configure(bg=BG_MAIN)

    card = tkinter.Frame(user_window, bg=BG_CARD, padx=35, pady=30, relief="ridge", bd=2)
    card.pack(expand=True)

    tkinter.Label(card,text="Hello Dear User!",font=("Arial", 28, "bold"),bg=BG_CARD,fg=FG_TEXT).pack(pady=40)
    

    tkinter.Label(card, text="car plate", font=("Arial", 14, "bold"),bg=BG_CARD,fg=FG_TEXT).pack(pady=(10, 3))
    plate_entry = tkinter.Entry(card, font=("Arial", 14), width=25)
    plate_entry.pack()

    def get_inputs():
        entered_plate = plate_entry.get().strip().upper()
        if not entered_plate:
            messagebox.showwarning("ERROR", "Please enter car plate", parent=user_window)
            return

        with open("cars.txt", "r") as file:
            stolen_plates = [
                line.split(",")[0].strip().upper().replace(" ", "").replace("-", "")
                for line in file
                if line.strip()
        ]

        clean_plate = entered_plate.replace(" ", "").replace("-", "")
        if clean_plate in stolen_plates:
            next_window = tkinter.Toplevel(user_window)
            next_window.title("Stolen Car Found")
            next_window.geometry("450x300")
            next_window.configure(bg=BG_MAIN)
            card = tkinter.Frame(next_window, bg=BG_CARD, padx=35, pady=30, relief="ridge", bd=2)
            card.pack(expand=True)
            tkinter.Label(card, text="Stolen Car Found!", font=("Arial", 24, "bold"),bg=BG_CARD, fg=ACCENT_RED).pack(pady=50)
        else:
            messagebox.showwarning("Car Not Found", "Car not found", parent=user_window)

        


        
    tkinter.Button(card,text="Submit",font=("Arial", 14, "bold"),bg=ACCENT_RED,fg=FG_DARK,activebackground="#eba0ac",command=get_inputs,).pack(pady=15)


window=tkinter.Tk()
window.title("stolen cars")
window.geometry("600x500")
window.configure(bg=BG_MAIN)


main_card = tkinter.Frame(window, bg=BG_CARD, padx=40, pady=35, relief="ridge", bd=2)

main_card.pack(expand=True)

tkinter.Label(main_card,text="Please Select Your Role",font=("Segoe UI", 22, "bold"),
bg=BG_CARD,fg=FG_TEXT,).pack(pady=(0, 30))

tkinter.Button(main_card,text="Admin",font=("Segoe UI", 15, "bold"),width=18,height=2,
    bg=ACCENT_BLUE,fg=FG_DARK,activebackground=ACCENT_BLUE_HOVER,
    cursor="hand2",command=open_admin,).pack(pady=12)

tkinter.Button(main_card,text="User",font=("Segoe UI", 15, "bold"),
width=18,height=2,bg=ACCENT_RED,fg=FG_DARK,activebackground="#eba0ac",
cursor="hand2",command=open_user,).pack(pady=12)

window.mainloop()




