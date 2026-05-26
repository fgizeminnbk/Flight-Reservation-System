from tkinter import *
from PIL import Image,ImageTk
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from tkinter import ttk
from ticketOperations import TicketOperations

from tkinter import messagebox
current_user_email=sys.argv[1] if len(sys.argv)>1 else None
tree=None
root=Tk()
root.title("Flight Reservation System")
root.geometry("600x600")
root.resizable(False,False)
root.config(bg="#EAEAEA")
frame=Frame(root,bg="#3F4A54",bd=0)

frame.place(x=475,y=390,width=420,height=262)

db3=TicketOperations()
def showReservations():
    
    global tree
    columns=("fullname","gender","email","birthdate","flight_number","departure_city","destination_city","seat","departure_date","departure_time")
    x_scroll=Scrollbar(root,orient=HORIZONTAL)
    x_scroll.place(x=20,y=520,width=560)
    tree=ttk.Treeview(root,columns=columns,show="headings",xscrollcommand=x_scroll.set)
    for col in columns :
        tree.heading (col,text=col.capitalize())
        tree.column(col,width=150)
        
    tree.place(x=20,y=150,width=560,height=350)
    x_scroll.config(command=tree.xview)
    tickets=db3.getticketbyemail(current_user_email)
    for ticket in tickets:
         tree.insert("","end",
                      
                      values=(
                      
                     ticket.get("fullname",""),
                     ticket.get("gender",""),
                     ticket.get("email",""),
                     ticket.get("birthdate",""),
                    ticket.get("flight_number",""),
                    ticket.get("departure_city",""),
                     ticket.get("destination_city",""),
                     ticket.get("seat",""),
                     ticket.get("departure_date",""),
                     ticket.get("departure_time",""),
                      ), 
                        tags=(ticket.get("ticket_id",""),)
         )
     
    

reservations_image=Image.open("images/reservations_image.png")

reservations_image=reservations_image.resize((600,600))

reservations_photo=ImageTk.PhotoImage(reservations_image)

image_label= Label(
  
   root,
    image=reservations_photo,
    
    bd=0
)
image_label.place(x=0,y=0)
db3=TicketOperations()

btn_font=("Arial",13)
btn_bg="#041C4A"
btn_fg="white"
btn_active="#1E5ED8"
def deleteFlight(): 
    selected=tree.selection()
    if not selected:
        messagebox.showinfo("warning","flight not selected")
        return
    for item in selected:
        values=tree.item(item,"values")
        ticket_id=tree.item(item,"tags")[0]  
        print(f"ID being deleted: {ticket_id}")

        if db3.deleteTicket(ticket_id):
            tree.delete(item)
        else:
             messagebox.showinfo("warning","flight not found in db")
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
        height=2,
        anchor="w",
        padx=20,
        command=command

    ).place(x=x,y=y)
create_button("delete",deleteFlight,220,543)




showReservations()
root.mainloop()