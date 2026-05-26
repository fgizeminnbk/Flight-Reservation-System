from tkinter import*
from tkinter import messagebox
import subprocess
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from ticketOperations import TicketOperations
ticket_ids = [t.strip() for t in sys.argv[2].split(",")]


flight_number=sys.argv[1] if len(sys.argv)>1 else None
db=TicketOperations()
occupid_seat=db.getfullseats(flight_number)
root=Tk()

if len(sys.argv)>2:
     ticket_ids=sys.argv[2].split(",")
     
else:
     print("error")
current_index=0
selected_seat=None
buttons={}
def selectedseat(seatno):
     print(seatno)
     
def openTicket():
      subprocess.Popen(["python","templates/ticketGUI.py"])  
def seat_click(seat_no):
    global selected_seat,current_index
    answer=messagebox.askyesno("Confirm seat",f"Do you wanto to select{seat_no}?")
    if answer:
        ticket_id=ticket_ids[current_index]
    
       
        db.assign_seat(ticket_id,seat_no)
        
        buttons[seat_no].config(state=DISABLED,bg="red")
        current_index+=1
        if current_index>=len(ticket_ids):
             messagebox.showinfo("done","all steat selected")
             root.destroy()

seats=["1A","1B","1C","2A","2B","2C"]


row=0
col=0

for seat in seats:      
    if seat in occupid_seat:

        btn=Button(root,
        text=seat,
        width=6,
        state=DISABLED
    )
    else:
          btn=Button(root,
        text=seat,
        width=6,
        command=lambda s=seat: seat_click(s)
          )
    btn.grid(row=row,column=col,padx=5,pady=5)
    buttons[seat]=btn
    
    col+=1
    if col >2:
        col=0
        row+=1
        

root.mainloop() 