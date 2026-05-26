from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import sys
email=sys.argv[1] if len(sys.argv)>1 else None
import sys
import os

from datetime import datetime
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from ticketOperations import TicketOperations
class TicketGUI:
    def __init__(self,root,email):
        self.root=root
        self.root.title("Flight Reservation System")
        
        self.root.geometry("600x600")
        self.root.resizable(False,False)
        self.root.config(bg="#EAEAEA")
        self.db=TicketOperations()
        self.ticket=self.db.get_last_ticket_byemail(email)

        if not self.ticket:
            messagebox.showerror("error","no ticket found")
            self.root.destroy()
            return
        self.create_gui()

    def create_gui(self) :
        ticket_image=Image.open("images/ticket_image.png")

        ticket_image=ticket_image.resize((600,600))

        self.ticket_photo=ImageTk.PhotoImage(ticket_image)

        self.canvas=Canvas(self.root,width=600,height=600)
        self.canvas.pack()
        self.canvas.create_image(0,0,anchor="nw",image=self.ticket_photo)
        self.ticket_info()
    def ticket_info(self):
        t=self.ticket
        self.canvas.create_text(100,200,text=t["fullname"],font=("Arial",14))
        self.canvas.create_text(400,200,text=t["flight_number"],font=("Arial",14))
        self.canvas.create_text(260,350,text=t["departure_city"],font=("Arial",14))
        self.canvas.create_text(450,350,text=t["destination_city"],font=("Arial",14))
        self.canvas.create_text(90,350,text=t["departure_date"],font=("Arial",14))
        self.canvas.create_text(400,500,text=t["departure_time"],font=("Arial",14))
        self.canvas.create_text(100,500,text=t.get("seat","N/A"),font=("Arial",14))




root=Tk()
app=TicketGUI(root,email)
root.mainloop()