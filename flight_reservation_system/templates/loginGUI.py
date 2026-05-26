from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox
import subprocess
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from loginOperations import LoginOperations


db=LoginOperations()
def login():
    email=mail_entry.get()
    
    password=password_entry.get()
    role=db.login_user(email,password)

    if role =="admin":
      root.destroy()
      subprocess.Popen(["python","templates/adminGUI.py"])
    elif role =="user":
      root.destroy()
      subprocess.Popen(["python","templates/userGUI.py",email])
    else:
      messagebox.showerror("error","wrong email or password")

 
root=Tk()
root.title("Flight Reservation System")

root.geometry("1366x768")
root.resizable(False,False)

bg_image=Image.open("images/login_image.png")
bg_image=bg_image.resize((1366,768))
bg_photo=ImageTk.PhotoImage(bg_image)

bg_label=Label(root,image=bg_photo)
bg_label.place(x=0,y=0,relwidth=1,relheight=1)



frame=Frame(root,bg="#3F4A54",bd=0)

frame.place(x=470,y=390,width=420,height=262)

def open_register():
   
    subprocess.Popen(["python","templates/registerGUI.py"])

mail_entry=Entry(
    frame,
     font=("Arial",14),
     width=25,
     relief=FLAT

)
mail_entry.pack(pady=25,ipady=4)

password_entry=Entry(
     frame,
     font=("Arial",14),
     width=25,
     relief=FLAT,
     show="*"
)
password_entry.pack(pady=10,ipady=4)

login_btn=Button(
     frame,
     text="Login",
     font=("Arial",16,"bold"),
     bg="#1E90FF",
     fg="white",
     width=20,
     height=1,
     command=login

)
login_btn.pack(pady=10)

register_label=Label(
    frame,
    text="Don't have an account",
   
     font=("Arial",12),
     fg="white",
     bg="#1c2b45"

)
register_label.pack()


info_label=Label(
    frame,
    text="Please enter your email and password.",
   
     font=("Arial",12),
     fg="white",
     bg="#1c2b45"

)
info_label.place(x=60,y=0,width=300,height=20)

register_btn=Button(
    frame,
     text="Register",
     font=("Arial",12,"bold"),
     bg="#1c2b45",
     fg="#1E90FF",
    bd=0,
    cursor="hand2",
   command=open_register


)
register_btn.pack()


   
root.mainloop()






