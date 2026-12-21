from email.policy import default
import tkinter
from tkinter import messagebox
from tkinter import ttk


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

CARS_PATH = "C:\\Users\\yoyo8\\Downloads"
GOVERNMENTS = [
    "Cairo", "Giza", "Alexandria", "Dakahlia", "Red Sea",
    "Beheira", "Fayoum", "Gharbia", "Ismailia",
    "Menofia", "Minya", "Qaliubiya", "New Valley", "Suez", "Aswan", "Assiut", "Beni Suef",
    "Port Said", "Damietta", "Sharkia", "South Sinai", "Kafr El Sheikh",
    "Matrouh", "Luxor", "Qena", "North Sinai", "Sohag",
]


def _read_cars_rows():
    rows = []
    try:
        with open(CARS_PATH, "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                parts = [p.strip() for p in line.split(",")]#strip removes white spaces, split after every comma 
                plate = parts[0].upper().replace(" ", "").replace("-", "") if len(parts) > 0 else ""
                model = parts[1] if len(parts) > 1 and parts[1] else "Unknown"
                color = parts[2] if len(parts) > 2 and parts[2] else "Unknown"
                gov = parts[3] if len(parts) > 3 else ""
                loc = parts[4] if len(parts) > 4 else ""
                if plate:
                    rows.append([plate, model, color, gov, loc])
    except FileNotFoundError:
        pass
    return rows


def _write_cars_rows(rows):
    with open(CARS_PATH, "w", encoding="utf-8") as file:
        for r in rows:
            clean = [str(x).replace(",", " ").strip() for x in r[:5]] #takes up the first 5 items of row r, 
            #converts each into a string, replaces any commas with a space, and strips extra spaces.
            while len(clean) < 5:
                clean.append("")
            file.write(",".join(clean) + "\n")# joins the 5 items with commas and adds a newline at the end so each car sits on its own line.
def open_admin():
    admin_window = tkinter.Toplevel(window)
    admin_window.title("Admin Login")
    admin_window.geometry("600x500")
    admin_window.configure(bg=BG_MAIN)# add properties to the window

    card = tkinter.Frame(admin_window, bg=BG_CARD, padx=35, pady=30, relief="ridge", bd=2)
    card.pack(expand=True) # ".pack()" adds a widget to the window and expand=true makes it in the middle 

    tkinter.Label(card, text="Hello admin!", font=("Arial", 28, "bold"), bg=BG_CARD, fg=FG_TEXT).pack(pady=30)
    tkinter.Label(card, text="Username", font=("Arial", 14, "bold"), bg=BG_CARD, fg=FG_TEXT).pack(pady=(10, 3))
    username_entry = tkinter.Entry(card, font=("Arial", 14), width=25)
    username_entry.pack()

    tkinter.Label(card, text="Password", font=("Arial", 14, "bold"), bg=BG_CARD, fg=FG_TEXT).pack(pady=(12, 3))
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
            new_window.geometry("900x560")
            new_window.configure(bg=BG_MAIN)

            form = tkinter.Frame(new_window, bg=BG_CARD, padx=12, pady=12, relief="ridge", bd=2)
            form.pack(fill="x", padx=16, pady=12)

            tkinter.Label(form, text="Plate", bg=BG_CARD, fg=FG_TEXT).grid(row=0, column=0, padx=3)
            e_plate = tkinter.Entry(form, width=11)
            e_plate.grid(row=0, column=1, padx=3)

            tkinter.Label(form, text="Model", bg=BG_CARD, fg=FG_TEXT).grid(row=0, column=2, padx=3)
            e_model = tkinter.Entry(form, width=14)
            e_model.grid(row=0, column=3, padx=3)

            tkinter.Label(form, text="Color", bg=BG_CARD, fg=FG_TEXT).grid(row=0, column=4, padx=3)
            e_color = tkinter.Entry(form, width=10)
            e_color.grid(row=0, column=5, padx=3)

            tkinter.Label(form, text="Gov", bg=BG_CARD, fg=FG_TEXT).grid(row=0, column=6, padx=3)
            c_gov = ttk.Combobox(form, values=[""] + GOVERNMENTS, state="readonly", width=13)
            c_gov.grid(row=0, column=7, padx=3)
            c_gov.set("")

            tkinter.Label(form, text="Location", bg=BG_CARD, fg=FG_TEXT).grid(row=0, column=8, padx=3)
            e_loc = tkinter.Entry(form, width=14)
            e_loc.grid(row=0, column=9, padx=3)

            cols = ("plate", "model", "color", "governorate", "location")
            tree = ttk.Treeview(new_window, columns=cols, show="headings", height=14)
            for col in cols:
                tree.heading(col, text=col.capitalize())
                tree.column(col, width=160, anchor="center")
            tree.pack(fill="both", expand=True, padx=16, pady=8)

            def refresh_tree():
                tree.delete(*tree.get_children())#deletes all the rows from the tree 
                for row in _read_cars_rows():
                    tree.insert("", "end", values=tuple(row))# adds the rows again

            def save_tree():
                rows = [list(tree.item(i, "values")) for i in tree.get_children()]
                _write_cars_rows(rows)# looks for the value in the tree by looping over the id

            def on_select(event=None):
                sel = tree.selection()
                if not sel:
                    return
                vals = tree.item(sel[0], "values")
                e_plate.delete(0, "end"); e_plate.insert(0, vals[0])
                e_model.delete(0, "end"); e_model.insert(0, vals[1])
                e_color.delete(0, "end"); e_color.insert(0, vals[2])
                c_gov.set(vals[3] if vals[3] in GOVERNMENTS else "")
                e_loc.delete(0, "end"); e_loc.insert(0, vals[4])

            tree.bind("<<TreeviewSelect>>", on_select)

            def add_car():
                plate = e_plate.get().strip().upper().replace(" ", "").replace("-", "")
                model = e_model.get().strip()
                color = e_color.get().strip()
                gov = c_gov.get().strip()
                loc = e_loc.get().strip()
                if not plate or not model or not color:
                    messagebox.showwarning("Warning", "Enter Plate, Model, and Color", parent=new_window)
                    return
                tree.insert("", "end", values=(plate, model, color, gov, loc))
                save_tree()

            def edit_car():
                sel = tree.selection()
                if not sel:
                    messagebox.showwarning("Warning", "Select a row to edit", parent=new_window)
                    return
                plate = e_plate.get().strip().upper().replace(" ", "").replace("-", "")
                model = e_model.get().strip()
                color = e_color.get().strip()
                gov = c_gov.get().strip()
                loc = e_loc.get().strip()
                if not plate or not model or not color:
                    messagebox.showwarning("Warning", "Enter Plate, Model, and Color", parent=new_window)
                    return
                tree.item(sel[0], values=(plate, model, color, gov, loc))
                save_tree()

            def delete_car():
                sel = tree.selection()
                if not sel:
                    messagebox.showwarning("Warning", "Select a row to delete", parent=new_window)
                    return
                for item in sel:
                    tree.delete(item)
                save_tree()

            btns = tkinter.Frame(new_window, bg=BG_MAIN)
            btns.pack(pady=10)
            tkinter.Button(btns, text="Add", bg=ACCENT_GREEN, fg=FG_DARK, width=12, command=add_car).pack(side="left", padx=6)
            tkinter.Button(btns, text="Edit", bg=ACCENT_BLUE, fg=FG_DARK, width=12, command=edit_car).pack(side="left", padx=6)
            tkinter.Button(btns, text="Delete", bg=ACCENT_RED, fg=FG_DARK, width=12, command=delete_car).pack(side="left", padx=6)
            tkinter.Button(btns, text="Refresh", bg=BG_INPUT, fg=FG_DARK, width=12, command=refresh_tree).pack(side="left", padx=6)

            refresh_tree()
        else:
            messagebox.showwarning("Warning", "Incorrect Username or Password")

    tkinter.Button(card, text="Submit", font=("Arial", 14, "bold"),
                   width=15, bg=ACCENT_BLUE, fg=FG_DARK, activebackground=ACCENT_BLUE_HOVER, cursor="hand2", command=get_inputs).pack(pady=15)


def open_user():
    user_window = tkinter.Toplevel(window)
    user_window.title("User Panel")
    user_window.geometry("600x500")
    user_window.configure(bg=BG_MAIN)

    card = tkinter.Frame(user_window, bg=BG_CARD, padx=35, pady=30, relief="ridge", bd=2)
    card.pack(expand=True)

    tkinter.Label(card, text="Hello Dear User!", font=("Arial", 28, "bold"), bg=BG_CARD, fg=FG_TEXT).pack(pady=40)

    tkinter.Label(card, text="car plate", font=("Arial", 14, "bold"), bg=BG_CARD, fg=FG_TEXT).pack(pady=(10, 3))
    plate_entry = tkinter.Entry(card, font=("Arial", 14), width=25)
    plate_entry.pack()

    def get_inputs():
        entered_plate = plate_entry.get().strip().upper()
        if not entered_plate:
            messagebox.showwarning("ERROR", "Please enter car plate", parent=user_window)
            return

        rows = _read_cars_rows()
        clean_plate = entered_plate.replace(" ", "").replace("-", "")
        matched_index = next((i for i, r in enumerate(rows) if r[0] == clean_plate), None)

        if matched_index is not None:
            next_window = tkinter.Toplevel(user_window)
            next_window.title("Stolen Car Found")
            next_window.geometry("600x520")
            next_window.configure(bg=BG_MAIN)

            report_card = tkinter.Frame(next_window, bg=BG_CARD, padx=35, pady=30, relief="ridge", bd=2)
            report_card.pack(expand=True)

            tkinter.Label(report_card, text="Stolen Car Found!", font=("Arial", 24, "bold"), bg=BG_CARD, fg=ACCENT_RED).pack(pady=(0, 20))

            tkinter.Label(report_card, text="Choose Government", font=("Segoe UI", 12, "bold"), bg=BG_CARD, fg=FG_TEXT).pack(pady=(10, 6))
            gov_combo = ttk.Combobox(report_card, values=GOVERNMENTS, state="readonly", width=28, font=("Segoe UI", 11))
            gov_combo.pack(pady=5)
            gov_combo.current(0)

            tkinter.Label(report_card, text="location", font=("Arial", 14, "bold"), bg=BG_CARD, fg=FG_TEXT).pack(pady=(12, 3))
            location_entry = tkinter.Entry(report_card, font=("Arial", 14), width=25)
            location_entry.pack()

            def submit_government():
                selected_gov = gov_combo.get().strip()
                location = location_entry.get().strip()
                if not location:
                    messagebox.showwarning("Warning", "Please enter location", parent=next_window)
                    return
                if not selected_gov:
                    messagebox.showwarning("Warning", "Please select a government.", parent=next_window)
                    return

                rows[matched_index][3] = selected_gov
                rows[matched_index][4] = location
                _write_cars_rows(rows)

                messagebox.showinfo("Selected", f"Saved: {selected_gov}, {location}", parent=next_window)
                next_window.destroy()

            tkinter.Button(report_card, text="Submit", font=("Arial", 14, "bold"),
                           bg=ACCENT_RED, fg=FG_DARK, activebackground="#eba0ac", command=submit_government).pack(pady=15)
        else:
            messagebox.showwarning("Car Not Found", "Car not found", parent=user_window)

    tkinter.Button(card, text="Submit", font=("Arial", 14, "bold"),
                   bg=ACCENT_RED, fg=FG_DARK, activebackground="#eba0ac", command=get_inputs).pack(pady=15)


window = tkinter.Tk()
window.title("stolen cars")
window.geometry("600x500")
window.configure(bg=BG_MAIN)

main_card = tkinter.Frame(window, bg=BG_CARD, padx=40, pady=35, relief="ridge", bd=2)
main_card.pack(expand=True)

tkinter.Label(main_card, text="Please Select Your Role", font=("Segoe UI", 22, "bold"),
              bg=BG_CARD, fg=FG_TEXT).pack(pady=(0, 30))

tkinter.Button(main_card, text="Admin", font=("Segoe UI", 15, "bold"), width=18, height=2,
               bg=ACCENT_BLUE, fg=FG_DARK, activebackground=ACCENT_BLUE_HOVER,
               cursor="hand2", command=open_admin).pack(pady=12)

tkinter.Button(main_card, text="User", font=("Segoe UI", 15, "bold"),
               width=18, height=2, bg=ACCENT_RED, fg=FG_DARK, activebackground="#eba0ac",
               cursor="hand2", command=open_user).pack(pady=12)

window.mainloop()
