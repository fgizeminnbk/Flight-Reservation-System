from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import re
from passenger import Passenger
from loginOperations import LoginOperations
from datetime import datetime
db=LoginOperations()

root=Tk()

root.title("Flight Reservation System")
root.geometry("680x770")
root.resizable(False,False)
root.config(bg="#EAEAEA")
frame=Frame(root,bg="#3F4A54",bd=0)

frame.place(x=475,y=390,width=420,height=262)
#bu iki fonk ekledm
def is_valid_email(email):
      pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
      return re.match(pattern, email)
   
def is_strong_password(password):
      if len(password) < 8:
         return False
      if not any(char.isdigit() for char in password):
         return False
      if not any(char.isupper() for char in password):
         return False
      if not any(char.islower() for char in password):
         return False
      return True
def is_valid_phone(phone):
   if not phone.isdigit():
      return False
   if phone.startswith("0"):
      return False
   if len(phone)!=10:
      return False
   return True
def format_date(event):
   text=text4.get().replace("/","")
   text=''.join(filter(str.isdigit,text))
   new_text=""

   if len(text)>=2:
      new_text+=text[:2]+"/"
   else:
      new_text+=text
   if len(text)>=4:
      new_text+=text[2:4]+"/"
      new_text+=text[4:8]
   elif len(text)>2:
      new_text+=text[2:4]
   text.delete(0,END) 
   text.insert(0,new_text)
def is_valid_date(date_text):
   try:
      datetime.strptime(date_text,"%d/%m/%Y")
      return True
   except:
      return False

def createAccount():
   fullname=text1.get()
   email=text2.get()
   phone=text3.get()
   birthdate=text4.get()
   if not is_valid_date(birthdate):
      messagebox.showerror("Error", "Date  must be DD/MM/YYYY")
      return
   password=text5.get()
            #buradan
   confirm_password = text6.get()

   if not (fullname and email and phone and birthdate and password):
      messagebox.showwarning("Missing information", "Please fill in all fields!")
      return
   
   if not is_valid_email(email):
      messagebox.showerror("Format error", "Invalid email address!")
      return
   
   if not is_strong_password(password):
      messagebox.showerror("Weak password", "The password must be at least 8 characters long, include a number, and at least one uppercase and one lowercase letter!")
      return
   if not is_valid_phone(phone):
       messagebox.showerror("Error", "Phone number must be 10 digit and cannot start with 0")
       return
   
   if password != confirm_password:
      messagebox.showerror("Error", "Passwords do not match!")
      return
   
   user =Passenger(fullname, email,phone,birthdate,password)
   if db.add_user(user):
      messagebox.showinfo("success","User added")
   else:
      messagebox.showinfo("error","email already exist")
   
register_image=Image.open("images/register_image.png")

register_image=register_image.resize((680,770))

register_photo=ImageTk.PhotoImage(register_image)

image_label= Label(
  
   root,
    image=register_photo,
    
    bd=0
)
image_label.place(x=0,y=0)


btn_font=("Arial",13)
btn_bg="#041C4A"
btn_fg="white"
btn_active="#1E5ED8"

def create_button(text,command,x,y,active=False):
    color=btn_active if active else btn_bg

    Button(
       root,
        text=text,
        font=btn_font,
        bg=color,
        fg=btn_fg,
        activebackground="#2E6EF7",
        activeforeground="white",
        bd=0,
        width=36,
        height=2,
        anchor="w",
        padx=20,
        command=command

    ).place(x=x,y=y)
create_button("Create account",createAccount,270,700)


text1=Entry(root,font=("Arial",12),bd=2)
text2=Entry(root,font=("Arial",12),bd=2)

text3=Entry(root,font=("Arial",12),bd=2)

text4=Entry(root,font=("Arial",12),bd=2)
text4.bind("<KeyRelease>",format_date)
text5=Entry(root,font=("Arial",12),bd=2)

text6=Entry(root,font=("Arial",12),bd=2)

text1.place(x=270,y=240,width=350,height=40)
text2.place(x=270,y=310,width=350,height=40)
text3.place(x=270,y=380,width=350,height=40)
text4.place(x=270,y=450,width=350,height=40)
text5.place(x=270,y=510,width=350,height=40)
text6.place(x=270,y=580,width=350,height=40)

if __name__ == "__main__" :
 root.mainloop()