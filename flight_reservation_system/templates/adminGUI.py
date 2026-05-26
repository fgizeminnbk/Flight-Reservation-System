from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
from tkinter import ttk
import subprocess
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from loginOperations import LoginOperations
from flightOperations import FlightOperations
from ticketOperations import TicketOperations
from evaluationOperations import EvaluationOperations

tree=None
root=Tk()
root.title("Flight Reservation System")
root.geometry("1200x640")
root.resizable(False,False)
root.config(bg="#EAEAEA")
db2=FlightOperations()
db3=EvaluationOperations()
db4=TicketOperations()
def showEvaluations():
    addUser_button.place_forget()
    deleteUser_button.place_forget()
    deleteFlight_button.place_forget()
    global tree
    columns=("fullname","email","message","category")
    x_scroll=Scrollbar(root,orient=HORIZONTAL)
    x_scroll.place(x=300,y=580,width=850)
    tree=ttk.Treeview(root,columns=columns,show="headings",xscrollcommand=x_scroll.set)
    for col in columns :
        tree.heading (col,text=col.capitalize())
        tree.column(col,width=150)
    tree.place(x=300,y=180,width=850,height=400)
    x_scroll.config(command=tree.xview)
    evaluations=db3.all_evaluations()
    for evaluation in evaluations:
         tree.insert("","end",values=(
                   evaluation.get("fullname",""),
                   evaluation.get("email",""),
                   evaluation.get("message",""),
                    evaluation.get("category",""),
                       
         ))

def showTickets():
    addUser_button.place_forget()
    deleteUser_button.place_forget()
    deleteFlight_button.place_forget()
    global tree
    columns=("fullname","gender","email","birthdate","flight_number","from","to","seat","departure_date","departure_time")
    x_scroll=Scrollbar(root,orient=HORIZONTAL)
    x_scroll.place(x=300,y=580,width=850)
    tree=ttk.Treeview(root,columns=columns,show="headings",xscrollcommand=x_scroll.set)
    for col in columns :
        tree.heading (col,text=col.capitalize())
        tree.column(col,width=150)
    tree.place(x=300,y=180,width=850,height=400)
    x_scroll.config(command=tree.xview)
    tickets=db4.all_tickets()
    for ticket in tickets:
         tree.insert("","end",values=(
                   ticket.get("fullname",""),
                        ticket.get("gender",""),
                      ticket.get("email",""),
                        ticket.get("birthdate",""),
                        ticket.get("flight_number",""),
                        ticket.get("from",""),
                        ticket.get("to",""),
                        ticket.get("seat",""),
                        ticket.get("departure_date",""),
                        ticket.get("departure_time","")
                        
                       
         ))



def showFlights():
    addUser_button.place_forget()
    deleteUser_button.place_forget()
    global tree
    columns=("flight_number","aircraft_type","departure_city","destination_city",
                 "departure_date","departure_time","arrival_date","arrival_time","total_capacity","ticket_price","duration",
                 "stopovers")
    x_scroll=Scrollbar(root,orient=HORIZONTAL)
    x_scroll.place(x=300,y=580,width=850)
    tree=ttk.Treeview(root,columns=columns,show="headings",xscrollcommand=x_scroll.set)
    for col in columns :
        tree.heading (col,text=col.capitalize())
        tree.column(col,width=150)
    tree.place(x=300,y=180,width=850,height=400)
    x_scroll.config(command=tree.xview)
    deleteFlight_button.place(x=270,y=600,width=150,height=40)
    flights=db2.all_flights()

    for flight in flights:
        
            tree.insert("","end",values=(
                    flight.get("flight_number",""),
                        flight.get("aircraft_type",""),
                       flight.get("departure_city",""),
                        flight.get("destination_city",""),
                        flight.get("departure_date",""),
                        flight.get("departure_time",""),
                        flight.get("arrival_date",""),
                        flight.get("arrival_time",""),
                        flight.get("total_capacity",""),
                        flight.get("ticket_price",""),
                        flight.get("duration",""),
                         flight.get("stopovers",""),
                        ))
def deleteFlight():
    selected=tree.selection()
    if not selected:
        messagebox.showinfo("warning","flight not selected")
        return
    for item in selected:
        values=tree.item(item,"values")
        flight_number=values[0]

        if db2.deleteFlight(flight_number):
            tree.delete(item)
        else:
             messagebox.showinfo("warning","flight not found in db")
def showPassengers():
    deleteFlight_button.place_forget()
    global tree
    
    columns=("fullname","email","phone","birthdate","role")
    tree=ttk.Treeview(root,columns=columns,show="headings")
    for col in columns :
        tree.heading (col,text=col.capitalize())
        tree.column(col,width=150)
    tree.place(x=300,y=180,width=850,height=400)
   
    deleteUser_button.place(x=270,y=600,width=150,height=40)
    addUser_button.place(x=500,y=600,width=150,height=40)
    users=db.all_users()

    for user in users:
        if user.get("role")=="user":
            tree.insert("","end",values=(
                        user.get("fullname",""),
                        user.get("email",""),
                        user.get("phone",""),
                        user.get("birthdate",""),
                        user.get("role",""),
                        ))
def deletePerson():
    selected=tree.selection()
    if not selected:
        messagebox.showinfo("warning","user not selected")
        return
    for item in selected:
        values=tree.item(item,"values")
        email=values[1]

        if db.deletePerson(email):
            tree.delete(item)
        else:
             messagebox.showinfo("warning","user not found in db")

  

db=LoginOperations()
text_box=Text(root,width=70,height=20)
text_box.pack(pady=20)

frame=Frame(root,bg="#3F4A54",bd=0)

frame.place(x=475,y=390,width=420,height=262)

def dashboard():
    deleteUser_button.place_forget()
    addUser_button.place_forget()
    deleteFlight_button.place_forget()
    print("dashboard")

def logout():
    addUser_button.place_forget()
    deleteUser_button.place_forget()
    deleteFlight_button.place_forget()
    root.destroy()
    subprocess.Popen(["python","templates/loginGUI.py"])

def open_evaluationForm():
    addUser_button.place_forget()
    deleteUser_button.place_forget()
    deleteFlight_button.place_forget()
    subprocess.Popen(["python","templates/evaluationFormGUI.py"])
def open_addFlightGUI():
   
    subprocess.Popen(["python","templates/addFlightGUI.py"])

def open_addUserGUI():
    subprocess.Popen(["python","templates/registerGUI.py"])


admin_image=Image.open("images/admin_image.png")

admin_image=admin_image.resize((1200,640))

admin_photo=ImageTk.PhotoImage(admin_image)

image_label= Label(
  
   root,
    image=admin_photo,
    
    bd=0
)

image_label.place(x=0,y=0)


sideBar=Frame(root,bg="#041C4A",width=210,height=500)
sideBar.place(x=0,y=140)
sideBar.pack_propagate(False)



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
create_sidebar_button("➕Add Flight",open_addFlightGUI)
create_sidebar_button("👥Passengers", showPassengers)
create_sidebar_button("✈Flights",showFlights)
create_sidebar_button("🎫Tickets",showTickets)
create_sidebar_button("📝Evaluation form",showEvaluations)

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
deleteUser_button=Button(
        root,
        text="❌Delete User",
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
        command=deletePerson
      
   )
deleteUser_button.place_forget()
addUser_button=Button(
        root,
        text="➕Add User",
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
        command=open_addUserGUI
      
   )
addUser_button.place_forget()

deleteFlight_button=Button(
        root,
        text="❌Delete Flight",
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
        command=deleteFlight
      
   )
deleteFlight_button.place_forget()
    
logout_btn.pack(side=BOTTOM,pady=20)


content_frame=Frame(
    root,
    bg="#DCEEFF",
    bd=0

)
warning_Label=Label(
    root,
    text="Please select the tableyou want to view from the menu",
    font=("Ariel",10,"bold italic"),
    bg="#3F4A54",
    fg="white",
    bd=0
)




img=Image.open("images/bluephoto_image.png")

img=img.resize((950,100))

photo=ImageTk.PhotoImage(img)

image_label2= Label(
  
   root,
    image=photo,
    
 bg="#FFFDD0"
)
image_label2.image=photo
image_label2.place(x=230,y=70)

if __name__ == "__main__" :
 root.mainloop()
