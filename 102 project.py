# import tkinter
# from tkinter import  messagebox
# # def phone_number():
#     phone=input("please enter your phone number that consists of 11 digits")
#     while not (len(phone)==11):
#         phone =input("please enter valid phone number")
#     return phone

#     GOVERNORATES = ["Alexandria", "Aswan", "Asyut", "Beheira", "Beni Suef", "Cairo",
#                 "Dakahlia", "Damietta", "Faiyum", "Gharbia", "Giza", "Ismailia",
#                 "Kafr El Sheikh", "Luxor", "Matrouh", "Minya", "Monufia", "New Valley",
#                 "North Sinai", "Port Said", "Qalyubia", "Qena", "Red Sea", "Sharqia",
#                 "Sohag", "South Sinai", "Suez"]

# window = tkinter.Tk()
# window.title("stolen car finder")
# window.geometry("600x500")


# frame=tkinter.Frame(window)
# frame.pack()

# label_result = tkinter.Label(window, text="")
# label_result.pack()
# # def admin():
#     fcar= open("C:\Users\rodyh\Desktop\project 102.txt","a")
#     def car_info():
#         plate = entry_plate.get()
#         model = entry_model.get()
#         color = entry_color.get()
        

#         if not plate or not model or not color:
#             messagebox.showwarning("Missing Info", "Please fill all fields!")
#             return
#         fcar.write(f"{plate},{model},{color}\n")

#         # Do whatever you want with the values here
#         result = f"Plate: {plate}\nModel: {model}\nColor: {color}"
#         label_result.config(text=result)
#         fcar.close()

# # def admin():
#     def car_info():
#         plate = entry_plate.get()
#         model = entry_model.get()
#         color = entry_color.get()

#         if not plate or not model or not color:
#             messagebox.showwarning("Missing Info", "Please fill all fields!")
#             return

#         with open(r"C:\Users\rodyh\Desktop\project 102 car info.txt", "a") as fcar:
#             fcar.write(f"{plate},{model},{color}\n")

#         messagebox.showinfo("Success", "Car saved!")
# # def admin_file():
# #     file=open("C:\Users\rodyh\Desktop\project 102.txt","w")



# # def show_choice():
#     choice = gov_box.get()                 
#     if choice == "":
#         messagebox.showwarning("Oops", "Please choose a governorate")
#     else:
#         messagebox.showinfo("You chose", choice)



# # tk.Label(root, text="Plate Number:").pack(pady=(20, 0))
# # entry_plate = tk.Entry(root, width=30)
# # entry_plate.pack()


# window.mainloop()