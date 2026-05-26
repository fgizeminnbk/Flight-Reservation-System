from tkinter import *
from tkinter import messagebox,ttk,simpledialog
from PIL import Image,ImageTk
import subprocess
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from ticketOperations import TicketOperations
from discountOperations import DiscountOperations
from priceCalculator import PriceCalculator
from flightOperations import FlightOperations
current_user_email=sys.argv[1] if len(sys.argv)>1 else None

root=Tk()
root.title("Flight Reservation System")
root.geometry("1200x640")
root.resizable(False,False)
root.config(bg="#EAEAEA")

frame=Frame(root,bg="#3F4A54",bd=0)
tree=None
db=FlightOperations()
def show_all_flight():
    
    global tree
    columns=("flight_number","from","to","date","time")
    x_scroll=Scrollbar(root,orient=HORIZONTAL)
    x_scroll.place(x=300,y=580,width=850)
    tree=ttk.Treeview(root,columns=columns,show="headings",xscrollcommand=x_scroll.set)
    for col in columns :
        tree.heading (col,text=col.capitalize())
        tree.column(col,width=150)
    tree.place(x=150,y=220,width=950,height=300)
    x_scroll.config(command=tree.xview)
    flights=db.all_flights()
    for flight in flights:
         tree.insert("","end",values=(
                   flight.get("flight_number",""),
                   flight.get("departure_city",""),
                    flight.get("destination_city",""),
                      flight.get("departure_date",""),
                      flight.get("departure_time",""),
                        
                       
         ))
    
     

def filtered():
    from_city=departure.get().lower()
    to_city=destination.get().lower()
    flights=db.all_flights()
    tree.delete(*tree.get_children())
    found=False
    for flight in flights:
        if(flight.get("departure_city","").lower()==from_city and flight.get("destination_city","").lower()==to_city):
             tree.insert("","end",values=(
                  flight.get("flight_number",""),
                   flight.get("departure_city",""),
                        flight.get("destination_city",""),
                      flight.get("departure_date",""),
                      flight.get("departure_time",""),
                        
                       
         ))
             found=True
    if not found:
            messagebox.showinfo("Info","flight not found")
    
def back():
     show_all_flight()


def detail():
     selected_item=tree.focus()
     if not selected_item:
          return
     values=tree.item(selected_item,"values")
     flight_number=values[0]
     flights=db.all_flights()
     selected_flight=None
     for flight in flights:
          if(
               flight.get("flight_number")==flight_number):
               selected_flight=flight
               break
     if not selected_flight:
               messagebox.showinfo("error","flight not found")
               return
     messagebox.showinfo(
               f"flight details",
               f"Flight no:{selected_flight.get('flight_number','')}\n"
               f"Aircraft Type:{selected_flight.get('aircraft_type','')}\n"
               f"From:{selected_flight.get('departure_city','')}\n"
               f"To:{selected_flight.get('destination_city','')}\n"
               f"Departure:{selected_flight.get('departure_date','')}\n"
               f"Departure time:{selected_flight.get('departure_time','')}\n"
               f"Arrival:{selected_flight.get('arrival_date','')}\n"
               f"Arrival time:{selected_flight.get('arrival_time','')}\n"
               f"Duration:{selected_flight.get('duration','')}\n"
               f"Stopovers:{selected_flight.get('stopovers','')}\n"
               f"Capacity:{selected_flight.get('total_capacity','')}"
                        
                         
          )
def select_class(ticket_class,price,flight):
     messagebox.showinfo(
          "Selected",
          f"Class:{ticket_class}\nPrice:{price} \n Flight:{flight.get('flight_number')}"
     )
     
def buyTicket():
     selected_item=tree.focus()
     if not selected_item:
          messagebox.showinfo("warning","firstly, select a flight")
          return
     values=tree.item(selected_item,"values")
     flight_number=values[0]
     flights=db.all_flights()
     selected_flight=None
     for flight in flights:
          if flight.get("flight_number")==flight_number:
               selected_flight=flight
               break
     if not selected_flight:
          messagebox.showinfo("error","flight not found")
          return
     passenger_count=simpledialog.askinteger(
          "Passenger count","how many passenger",
          minvalue=1,
          maxvalue=10
     )
     if not passenger_count:
          return



     price=int(selected_flight.get("ticket_price",0)) 
     
     top=Toplevel(root)
     top.title("Select class")
     top.geometry("400x400")
     discount_db=DiscountOperations()
     calc=PriceCalculator(price) 
     newPrice=calc.calculate_price(price,"business")
     
     eco_btn=Button(
         top,
        
          font=("Arial",16),
          bg="green",
          fg="white",
          width=15,
          height=3,
           command=lambda: [
               top.destroy(),
              subprocess.Popen(["python","templates/passengerinformationGUI.py",
                                str(passenger_count),
                                "economy",
                                selected_flight.get("flight_number")
               ])
          
           ]

     )
     eco_btn.pack(pady=20)
    
     
     bus_btn=Button(
         
         top,
        
          font=("Arial",16),
          bg="green",
          fg="white",
          width=15,
          height=3,
           command=lambda: [
               top.destroy(),
              subprocess.Popen(["python","templates/passengerinformationGUI.py",
                                str(passenger_count),
                                "business",
                                selected_flight.get("flight_number")
               ])
          
           ]

     )
     bus_btn.pack(pady=10)
    
     eco_btn.config(text=f"Economy\n{price}")
     bus_btn.config(text=f"Business\n{newPrice}")
     def use_discount():
      discount=discount_db.get_discount(current_user_email)

      new_eco=int(price - (price * discount / 100))
      new_bus=int(newPrice - (newPrice * discount / 100))
      eco_btn.config(text=f"Economy\n{new_eco}")
      bus_btn.config(text=f"Business\n{new_bus}")
      discount_db.clear_discount(current_user_email)
     discount_btn=Button(
         
         top,
        text="discount",
          font=("Arial",16),
          bg="#FFFDD0",
          fg="black",
          width=15,
          height=1,
           command=use_discount
     )
     discount_btn.pack(pady=30)

frame.place(x=475,y=390,width=420,height=262)

def search():
    print("search")
def open_flightsTable():
   pass
   

flights_image=Image.open("images/flights_image.png")

flights_image=flights_image.resize((1200,640))

flights_photo=ImageTk.PhotoImage(flights_image)

image_label= Label(
  
   root,
    image=flights_photo,
    
    bd=0
)
image_label.place(x=0,y=0)
btn_font=("Arial",13)
btn_bg="#041C4A"
btn_fg="white"
btn_active="#1E5ED8"
departure=ttk.Combobox(root,values=[
     "Istanbul","Ankara","Izmir","Trabzon","Antalya","Gaziantep","Artvin","Urfa","Ordu","Tokyo","Paris","Berlin"

])
departure.place(x=180,y=150,width=290,height=35)

destination=ttk.Combobox(root,values=[
    "Istanbul","Ankara","Izmir","Trabzon","Antalya","Gaziantep","Artvin","Urfa","Ordu","Tokyo","Paris","Berlin"
])
destination.place(x=659,y=150,width=290,height=35)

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
        width=13,
        height=2,
        anchor="w",
        padx=20,
        command=command

    ).place(x=x,y=y)
create_button("Search",filtered,950,139,active=True)
create_button("↩Back",back,200,530,active=True)
create_button("Detail",detail,390,530,active=True)
create_button("Buy Ticket",buyTicket,560,530,active=True)


show_all_flight()
root.mainloop()