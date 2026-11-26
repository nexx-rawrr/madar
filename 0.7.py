import tkinter as tk
from tkinter import messagebox
import winsound
 

commands = ["run","show","hide","beep","help","exit"]
usernames = []
passwords = []
accounts = []


a = input(": ")
if a in commands:
 if a == "run":
  root = tk.Tk()
  root.geometry("300x300")

  def press():
   username = entry_1.get()
   password = entry.get()
   print(f"Username: {username}, Password: {password}")
   if username in usernames and password in passwords:
    print("Logged In")
    usernames.append(username)
    passwords.append(password)
    accounts.append(username,password)
  def log_in():
   messagebox.showinfo("Title","Logged In")

  button = tk.Button(root,text=("Sign in"),command=log_in)
  button.pack(pady=130)
  butto = tk.Button(root,text="Register",command=lambda :(press(),log_in()))
  butto.place(x=124,y=170)
  entry = tk.Entry(root,width=18)
  entry.place(x=100,y=80)
  entry_1 = tk.Entry(root,width=18)
  entry_1.place(x=100,y=30)


  root.mainloop()
 if a == "beep":
  a1 = int(input("frequency: "))
  a2 = int(input("duration(ms): "))
  winsound.Beep(a1,a2)
else:
 print("Invalid Command")
 print(f"Use the following commands: {commands}")
 for i in range(3):
  print("-        ")



 
 

