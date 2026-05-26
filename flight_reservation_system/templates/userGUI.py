from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import subprocess
from tkinter import ttk
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from ticketOperations import TicketOperations
current_user_email=sys.argv[1] if len(sys.argv)>1 else None


 
root=Tk()
root.title("Flight Reservation System")
root.geometry("1200x640")
root.resizable(False,False)
root.config(bg="#EAEAEA")
def dashboard():
    print("dashboard")



def my_tickets():
    subprocess.Popen(["python","templates/myTicketGUI.py",current_user_email]) 
def flight_listings():
    print("flight_listings")
def logout():
     root.destroy()
     subprocess.Popen(["python","templates/loginGUI.py"])
def evulationform():
    print("evulationform")
def show_notifications():
    messagebox.showinfo("notifications","no message")
def openflightsGUI():
     subprocess.Popen(["python","templates/flightlistGUI.py",current_user_email])
def open_evaluationForm():
    subprocess.Popen(["python","templates/evaluationFormGUI.py"])
def open_travelGuide():
    subprocess.Popen(["python","templates/travelGuideGUI.py"])
def opencheckin():
     subprocess.Popen(["python","templates/checkin1GUI.py"])
def openGame():
     subprocess.Popen(["python","templates/discountGameGUI.py",current_user_email])
def mylastticket():
   subprocess.Popen(["python","templates/ticketGUI.py",current_user_email])
    
user_image=Image.open("images/user_image.png")

user_image=user_image.resize((1200,640))

user_photo=ImageTk.PhotoImage(user_image)

image_label= Label(
  
   root,
    image=user_photo,
    
    bd=0
)
image_label.place(x=0,y=0)



welcome_Label=Label(
    root,
    text=f"👋Hello, Welcome" ,
    font=("Arial",20,"bold"),
    bg="#EAF4FF",
    fg="#1A1A1A"

)
welcome_Label2=Label(
    root,
    text=f"Hello,Welcome " ,
    font=("Arial",10,"bold"),
    bg="#EAF4FF",
    fg="#1A1A1A",
    width=13

)
welcome_Label.place(x=280,y=82)
welcome_Label2.place(x=1059,y=20)
sideBar=Frame(root,bg="#041C4A",width=200,height=640)
sideBar.place(x=0,y=0)
sideBar2=Frame(root,bg="#FFFDD0",width=250,height=250)
sideBar2.place(x=920,y=200)
sideBar.pack_propagate(False)
sideBar2.pack_propagate(False)

    
img=Image.open("images/photo_image.jpg")

img=img.resize((250,250))

photo=ImageTk.PhotoImage(img)

image_label2= Label(
  
   sideBar2,
    image=photo,
    
 bg="#FFFDD0"
)
image_label2.image=photo
image_label2.place(x=0,y=0)

logo_label=Label(
    sideBar,
    text="✈SKYWAY\nAIRLINES",
    font=("Arial",20,"bold italic"),
    fg="white",
    bg="#041C4A",
    justify=LEFT,
    anchor="w",
    padx=20,
    pady=20

)

logo_label.pack(fill=X)
notification_btn=Button(
    root,
     text="🔔",
    font=("Arial",16),
    fg="#041C1A",
    bg="white",
    bd=0,
    command=show_notifications

)
notification_btn.place(x=952,y=10)


btn_font=("Arial",13)
btn_bg="#041C4A"
btn_fg="white"
btn_active="#1E5ED8"


def create_sidebar_button(text,command,active=False):
    color=btn_active if active else btn_bg

    Button(
        sideBar,
        text=text,
        font=btn_font,
        bg=color,
        fg=btn_fg,
        activebackground="#2E6EF7",
        activeforeground="white",
        bd=0,
        width=20,
        height=2,
        anchor="w",
        padx=20,
        command=command

    ).pack(pady=5)

    
    

create_sidebar_button("🏠 Dashboard",dashboard,active=True)

create_sidebar_button("✈ Flight listings",openflightsGUI)

create_sidebar_button("🎟 My Tickets",my_tickets)
create_sidebar_button("🎫My Last Ticket",mylastticket)
create_sidebar_button("🌍 Travel Guide",open_travelGuide)

create_sidebar_button("🎁 Gift Game",openGame)
create_sidebar_button("📝Evulation Form", open_evaluationForm)


logout_btn=Button(
        sideBar,
        text="↩Logout",
        font=btn_font,
        bg="#041C1A",
        fg="white",
        activebackground="#2E6EF7" ,
        activeforeground="white",
        bd=0,
        width=20,   
        height=2,
        anchor="w",
        padx=20,
        relief="flat",
        command=logout
       
      
   )
    
logout_btn.pack(side=BOTTOM,pady=20)






root.mainloop()

