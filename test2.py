# # # Stolen Car Checker - improved version
# # # Uses: input/print, if/elif/else (L1-2), while/for loops and lists (L3),
# # #       strings, split/strip/lower/isdigit and try/except (L5)

# # # ---------- 1) Load the stolen cars into a list (once, at the start) ----------
# # stolen_cars = []          # each item: [type, model, color, plate]
# # try:
# #     f = open("stolen_cars.txt", "r")
# #     for line in f:
# #         line = line.strip().lower()
# #         if line != "":                      # skip empty lines
# #             stolen_cars.append(line.split(","))
# #     f.close()
# # except FileNotFoundError:
# #     print("Error: stolen_cars.txt was not found.")

# # print("===== Stolen Car Checker =====")
# # print(len(stolen_cars), "stolen cars loaded.")

# # # ---------- 2) Keep checking cars until the user types 'q' ----------
# # while True:
# #     print()
# #     plate = input("Plate number (or q to quit): ").lower().replace(" ", "")
# #     if plate == "q":
# #         print("Goodbye!")
# #         break

# #     # Search by PLATE: it's unique, and a witness may get the color/model wrong
# #     match = None
# #     for car in stolen_cars:
# #         if car[3].replace(" ", "") == plate:
# #             match = car
# #             break

# #     if match is None:
# #         print("This car is NOT reported as stolen.")
# #         continue

# #     # ---------- 3) Ask the witness to confirm the description ----------
# #     print("WARNING: plate", plate.upper(), "is reported as stolen!")
# #     print("Reported car:", match[0].title(), match[1].title(), "-", match[2])
# #     looks = input("Does the car you saw look like this? (y/n): ").lower().strip()
# #     if looks != "y":
# #         print("Thanks - we'll note that the description may differ.")

# #     # ---------- 4) Get sighting details (with validation) ----------
# #     location = input("Where did you see the car? ").strip()
# #     time_seen = input("When did you see it? (date and time): ").strip()

# #     phone = input("Your phone number (11 digits): ").strip()
# #     while not (phone.isdigit() and len(phone) == 11):
# #         phone = input("Invalid. Please enter 11 digits: ").strip()

# #     # ---------- 5) Save the report ----------
# #     report = ("Plate: " + plate.upper() + " | Car: " + " ".join(match[:3]) +
# #               " | Matches description: " + looks +
# #               " | Location: " + location + " | Time: " + time_seen +
# #               " | Phone: " + phone + "\n")
# #     f = open("sightings.txt", "a")
# #     f.write(report)
# #     f.close()
# #     print("Thank you! Your report has been saved.")



# # Stolen Car Checker - GUI version (Tkinter, comes built into Python)
# # Keep stolen_cars.txt in the same folder as this file.

# import tkinter as tk
# from tkinter import messagebox
# import os

# FOLDER = os.path.dirname(os.path.abspath(__file__))
# STOLEN_FILE = os.path.join(FOLDER, "stolen_cars.txt")
# SIGHTINGS_FILE = os.path.join(FOLDER, "sightings.txt")

# BG = "#f4f6fb"
# CARD = "#ffffff"
# BLUE = "#2f5bea"
# RED = "#d93636"
# GREEN = "#1f9d55"


# def read_stolen_cars():
#     try:
#         f = open(STOLEN_FILE, "r")
#         data = f.read()
#         f.close()
#         return data
#     except FileNotFoundError:
#         messagebox.showerror("File missing", "Can't find stolen_cars.txt next to this program.")
#         return ""


# def check_car():
#     car_type = type_entry.get().lower().strip()
#     model = model_entry.get().lower().strip()
#     color = color_entry.get().lower().strip()
#     plate = plate_entry.get().lower().strip()

#     if car_type == "" or model == "" or color == "" or plate == "":
#         messagebox.showwarning("Missing info", "Please fill in all 4 car fields.")
#         return

#     car = car_type + "," + model + "," + color + "," + plate
#     stolen_data = read_stolen_cars()
#     is_stolen = ("\n" + car + "\n") in ("\n" + stolen_data + "\n")

#     if is_stolen:
#         result_label.config(text="⚠  This car IS reported as stolen!\nPlease tell us where and when you saw it.",
#                             fg=RED)
#         sighting_frame.pack(fill="x", padx=20, pady=(0, 20))
#     else:
#         result_label.config(text="✔  This car is NOT reported as stolen.", fg=GREEN)
#         sighting_frame.pack_forget()


# def submit_sighting():
#     location = location_entry.get().strip()
#     time_seen = time_entry.get().strip()
#     phone = phone_entry.get().strip()

#     if location == "" or time_seen == "" or phone == "":
#         messagebox.showwarning("Missing info", "Please fill in location, time and phone number.")
#         return
#     if len(phone) != 11 or not phone.isdigit():
#         messagebox.showwarning("Phone number", "The phone number must be 11 digits.")
#         return

#     car = (type_entry.get().lower().strip() + "," + model_entry.get().lower().strip() + "," +
#            color_entry.get().lower().strip() + "," + plate_entry.get().lower().strip())
#     report = ("Car: " + car + " | Location: " + location +
#               " | Time: " + time_seen + " | Phone: " + phone + "\n")

#     f = open(SIGHTINGS_FILE, "a")
#     f.write(report)
#     f.close()

#     messagebox.showinfo("Report saved", "Thank you! Your report has been saved.\n"
#                         "We will call you on " + phone + " if we need more information.")
#     clear_all()


# def clear_all():
#     for e in (type_entry, model_entry, color_entry, plate_entry,
#               location_entry, time_entry, phone_entry):
#         e.delete(0, tk.END)
#     result_label.config(text="")
#     sighting_frame.pack_forget()
#     type_entry.focus()


# def make_field(parent, label, row, hint=""):
#     tk.Label(parent, text=label, bg=CARD, font=("Segoe UI", 11)).grid(row=row, column=0, sticky="w", pady=6)
#     e = tk.Entry(parent, font=("Segoe UI", 11), width=28, relief="solid", bd=1)
#     e.grid(row=row, column=1, pady=6, padx=(10, 0))
#     if hint:
#         tk.Label(parent, text=hint, bg=CARD, fg="#8a93a6", font=("Segoe UI", 9)).grid(row=row, column=2, sticky="w", padx=8)
#     return e


# # ---------- Window ----------
# root = tk.Tk()
# root.title("Stolen Car Checker")
# root.configure(bg=BG)
# root.resizable(False, False)

# tk.Label(root, text="🚗  Stolen Car Checker", bg=BG, fg=BLUE,
#          font=("Segoe UI", 18, "bold")).pack(pady=(18, 2))
# tk.Label(root, text="Saw a suspicious car? Check if it has been reported stolen.",
#          bg=BG, fg="#555", font=("Segoe UI", 10)).pack(pady=(0, 12))

# # Car details card
# car_frame = tk.Frame(root, bg=CARD, padx=20, pady=15, highlightbackground="#dde2ee", highlightthickness=1)
# car_frame.pack(fill="x", padx=20, pady=(0, 12))
# tk.Label(car_frame, text="Car details", bg=CARD, font=("Segoe UI", 12, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 6))
# type_entry = make_field(car_frame, "Car type", 1, "e.g. Toyota")
# model_entry = make_field(car_frame, "Model", 2, "e.g. Corolla")
# color_entry = make_field(car_frame, "Color", 3, "e.g. White")
# plate_entry = make_field(car_frame, "Plate number", 4, "e.g. ABC123")

# buttons = tk.Frame(car_frame, bg=CARD)
# buttons.grid(row=5, column=0, columnspan=3, pady=(10, 0), sticky="w")
# tk.Button(buttons, text="Check car", command=check_car, bg=BLUE, fg="white",
#           font=("Segoe UI", 11, "bold"), relief="flat", padx=16, pady=4, cursor="hand2").pack(side="left")
# tk.Button(buttons, text="Clear", command=clear_all, font=("Segoe UI", 11),
#           relief="flat", padx=12, pady=4, cursor="hand2").pack(side="left", padx=8)

# result_label = tk.Label(root, text="", bg=BG, font=("Segoe UI", 12, "bold"), justify="left")
# result_label.pack(padx=20, pady=(0, 12), anchor="w")

# # Sighting card (only shown when the car is stolen)
# sighting_frame = tk.Frame(root, bg=CARD, padx=20, pady=15, highlightbackground=RED, highlightthickness=2)
# tk.Label(sighting_frame, text="Sighting details", bg=CARD, fg=RED,
#          font=("Segoe UI", 12, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 6))
# location_entry = make_field(sighting_frame, "Location", 1, "where you saw it")
# time_entry = make_field(sighting_frame, "Date & time", 2, "e.g. 25/11, 5 PM")
# phone_entry = make_field(sighting_frame, "Your phone", 3, "11 digits")
# tk.Button(sighting_frame, text="Submit report", command=submit_sighting, bg=RED, fg="white",
#           font=("Segoe UI", 11, "bold"), relief="flat", padx=16, pady=4,
#           cursor="hand2").grid(row=4, column=0, columnspan=3, pady=(10, 0), sticky="w")

# root.bind("<Return>", lambda event: check_car())
# type_entry.focus()
# root.mainloop()



import tkinter as tk
from tkinter import messagebox

def car_info():
    plate = entry_plate.get()
    model = entry_model.get()
    color = entry_color.get()

    if not plate or not model or not color:
        messagebox.showwarning("Missing Info", "Please fill all fields!")
        return

    # Do whatever you want with the values here
    result = f"Plate: {plate}\nModel: {model}\nColor: {color}"
    label_result.config(text=result)

# Window setup
root = tk.Tk()
root.title("Car Info")
root.geometry("300x250")

# Plate
tk.Label(root, text="Plate Number:").pack(pady=(20, 0))
entry_plate = tk.Entry(root, width=30)
entry_plate.pack()

# Model
tk.Label(root, text="Car Model:").pack(pady=(10, 0))
entry_model = tk.Entry(root, width=30)
entry_model.pack()

# Color
tk.Label(root, text="Car Color:").pack(pady=(10, 0))
entry_color = tk.Entry(root, width=30)
entry_color.pack()

# Submit button
tk.Button(root, text="Submit", command=car_info).pack(pady=15)

# Result label
label_result = tk.Label(root, text="", justify="left")
label_result.pack()

root.mainloop()