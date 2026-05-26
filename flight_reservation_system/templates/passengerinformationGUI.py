from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
from tkinter import messagebox,ttk
import uuid
import sys
import os
import re
import subprocess
from datetime import datetime
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from flightOperations import FlightOperations
from ticketOperations import TicketOperations

import sys
flight_db=FlightOperations()
ticket_db=TicketOperations()
flight_number=sys.argv[3] if len(sys.argv)>3 else None
flight=None
flights=flight_db.all_flights()

for f in flights:
    if f.get("flight_number")==flight_number:
      flight=f
      break
current_index=1
passenger_count=int(sys.argv[1]) if len(sys.argv)>1 else 1

passengers=[]
root=Tk()
root.title("Flight Reservation System")
root.geometry("600x600")
root.resizable(False,False)
root.config(bg="#EAEAEA")
frame=Frame(root,bg="#3F4A54",bd=0)
def is_valid_email(email):
      pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
      return re.match(pattern, email)
   


def format_date(event):
   text=text3.get().replace("/","")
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
   text3.delete(0,END)
   text3.insert(0,new_text)

def is_valid_date(date_text):
   try:
      datetime.strptime(date_text,"%d/%m/%Y")
      return True
   except:
      return False

ticket_ids=[]

frame.place(x=475,y=390,width=420,height=262)
gender_var=StringVar()

def continueButton():
    
    global current_index
    ticket_id=str(uuid.uuid4())
    ticket_ids.append(ticket_id)
    fullname=text1.get()
    gender=s.get()
    email=text2.get()
    birthDate=text3.get()
    if not flight:
        messagebox.showinfo("warning","flight not found")
        return


    if not (fullname and email and birthDate and gender):
      messagebox.showwarning("Missing information", "Please fill in all fields!")
      return
   
    if not is_valid_email(email):
      messagebox.showerror("Format error", "Invalid email address!")
      return
    if not is_valid_date(birthDate):
        messagebox.showerror("Error", "Date  must be DD/MM/YYYY")
  



    ticket_db.add_ticket({
        "ticket_id":ticket_id,
        "fullname": fullname,
        "gender":gender,
        "email": email,
        "birthdate":birthDate,
        "flight_number":flight.get("flight_number",""),
        "departure_city": flight.get("departure_city",""),
        "destination_city": flight.get("destination_city",""),
        "seat":None,
        "departure_date": flight.get("departure_date",""),
        "departure_time": flight.get("departure_time","")
         

    })
   
    
    current_index+=1
    if current_index>passenger_count:
       
        root.destroy()
        subprocess.Popen(["python","templates/seatsGUI.py",flight.get("flight_number"),",".join(ticket_ids)])
        return
    text1.delete(0,END)
    text2.delete(0,END)
    text3.delete(0,END)
    gender_var.set("")



passengerinformation_image=Image.open("images/passengerinformation_image.png")

passengerinformation_image=passengerinformation_image.resize((600,600))

passingerinformation_photo=ImageTk.PhotoImage(passengerinformation_image)

image_label= Label(
  
   root,
    image=passingerinformation_photo,
    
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
        width=20,
        height=3,
        anchor="w",
        padx=20,
        command=command

    ).place(x=x,y=y)
create_button("Continue",continueButton,400,530)


text1=Entry(root,font=("Arial",12),bd=2)
text2=Entry(root,font=("Arial",12),bd=2)
text3=Entry(root,font=("Arial",12),bd=2)


text1.place(x=20,y=80,width=570,height=60)
text2.place(x=20,y=320,width=570,height=60)
text3.place(x=20,y=440,width=570,height=60)

s=ttk.Combobox(root,values=[
    "Male","Female"
])
s.place(x=20,y=200,width=570,height=60)

root.mainloop()


