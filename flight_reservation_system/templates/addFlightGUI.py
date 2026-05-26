from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import sys
import os
from datetime import datetime, timedelta
sys.path.append(os.path.dirname(os.path.dirname(__file__)))


Flights_Data = {
    "Domestic lines": {
                  "Istanbul": {"Ankara": 65 , "Izmir": 70, "Trabzon": 105, "Antalya": 80, "Gaziantep": 100},
                  "Ankara": {"Trabzon": 75, "Artvin": 85},
                  "Ordu": {"Antalya": 210, "Gaziantep": 245},
                  "Izmir": {"Urfa": 105}                 
                },
    "International lines": {
                  "Istanbul": {"Tokyo": 670, "Londra": 240, "Paris": 210, "Berlin": 180},
                  "Ankara": {"Tokyo": 875, "Londra": 265, "Paris": 250, "Berlin": 195},
                  "Trabzon": {"Berlin": 385},
                  "Antalya": {"Paris": 260}
                }
}

def only_numbers(P):
    return P.isdigit() or P == ""

def calculate_arrival():
    try:
        departure_date = text3.get().strip()
        departure_time = text9.get().strip()
        duration = text6.get().strip()

        if not departure_date or not departure_time or not duration:
            return  

        if not duration.isdigit():
            return
        
        start_date = datetime.strptime(f"{departure_date} {departure_time}", "%d/%m/%Y %H:%M")
        arrival_date = start_date + timedelta(minutes = int(duration))

        text4.config(state = "normal")
        text4.delete(0, END)
        text4.insert(0, arrival_date.strftime("%d/%m/%Y"))
        text4.config(state = "readonly")

        text10.config(state = "normal")
        text10.delete(0, END)
        text10.insert(0, arrival_date.strftime("%H:%M"))
        text10.config(state = "readonly")

    except Exception as e:
        messagebox.showerror("Error", "The format is incorrect! It should be date: DD/MM/YY, Time: H:DD")
        print(f"Error!!!: {e}")


def refresh_departures(*args):
    menu = dep_menu["menu"]
    menu.delete(0, "end")
    f_type = type_var.get()

    if f_type in  Flights_Data:
        deps = list(Flights_Data[f_type].keys())
        for d in deps:
            menu.add_command(label=d, command= lambda v=d: dep_var.set(v))
        dep_var.set(deps[0])

def refresh_destinations(*args):
    menu = route_menu["menu"]  
    menu.delete(0, "end")   
    f_type = type_var.get() 
    d_dcity = dep_var.get()

    if d_dcity in Flights_Data.get(f_type, {}):
        dests = list(Flights_Data[f_type][d_dcity].keys())
        for dest in dests:
            menu.add_command(label=dest, command= lambda v =dest: route_var.set(v))
        route_var.set(dests[0])


def update_duration(*args):
    f_type = type_var.get()
    d_dcity = dep_var.get()
    r_city = route_var.get()

    try:
        duration = Flights_Data[f_type][d_dcity][r_city]
        text6.config(state="normal")
        text6.delete(0, END)
        text6.insert(0, str(duration))
        text6.config(state="readonly")
        calculate_arrival()
    except:
        pass






def addFlight():

   
    if not(text1.get() and text3.get() and text9.get() and text11.get()):
        messagebox.showwarning("Missing information", "Please fill in all required fields!!!")
           
        return


    


    from flight import Flight
    from flightOperations import FlightOperations
    db=FlightOperations()

    if not text1.get().startswith("TK"):
        messagebox.showwarning("Error", "The flight number must start with 'TK' !")
        return 
    
    dep_city = text2.get().strip().lower()
    dest_city = text8.get().strip().lower()
    
    flight=Flight(
        text1.get(),
        type_var.get(),
        dep_var.get(),
        route_var.get(),
        text3.get(),
        text9.get(),
        text4.get(),
        text10.get(),
        text5.get(),
        text11.get(),
        text6.get(),
        text12.get()
    )
    db.add_flight(flight)
    messagebox.showinfo("System", "The flight added successfully")


root=Tk()

root.title("Flight Reservation System")

root.geometry("680x680")
root.resizable(False,False)
vcmd = root.register(only_numbers)
root.config(bg="#EAEAEA")

dep_var = StringVar(root)
type_var = StringVar(root)
route_var = StringVar(root)

dep_var.trace("w", refresh_destinations)
type_var.trace("w", refresh_departures)
route_var.trace("w", update_duration)


frame=Frame(root,bg="#3F4A54",bd=0)


frame.place(x=475,y=390,width=420,height=262)
def clearFlightinformation():
 text1.delete(0,END)
 text2.delete(0,END)
 text3.delete(0,END)
 text4.delete(0,END)
 text5.delete(0,END)
 text6.delete(0,END)
 text7.delete(0,END)
 text8.delete(0,END)
 text9.delete(0,END)
 text10.delete(0,END)
 text11.delete(0,END)
 text12.delete(0,END)
def cancelPage():
    root.destroy()
addFlight_image=Image.open("images/addFlight_image.png")


addFlight_image=addFlight_image.resize((680,680))


addFlight_photo=ImageTk.PhotoImage(addFlight_image)

image_label= Label(
  
   root,
    image=addFlight_photo,
    
    bd=0
)

image_label.place(x=0,y=0)

btn_font=("Arial",13)
btn_bg="#AABCDE"
btn_fg="#0E0F0F"
btn_active="#1E5ED8"
def create_button(text,command,x,y,active=False):
    color=btn_active if active else btn_bg

    Button(
        root,
        text=text,
        font=btn_font,
        bg=color,
        fg=btn_fg,
        activebackground="#2EF7A3",
        activeforeground="#101211",
        bd=0,
        width=12,
        height=2,
        anchor="w",
        padx=10,
        command=command

    ).place(x=x,y=y)
create_button("Add Flight",addFlight,250,600)
create_button("Clear",clearFlightinformation,390,600)
create_button("Cancel",cancelPage,530,600)

text1=Entry(root,font=("Arial",12),bd=2)
text2=Entry(root,font=("Arial",12),bd=2)
text3=Entry(root,font=("Arial",12),bd=2)
text4=Entry(root,font=("Arial",12),bd=2)
text5=Entry(root,font=("Arial",12),bd=2)
text6=Entry(root,font=("Arial",12),bd=2)
text7=Entry(root,font=("Arial",12),bd=2)
text8=Entry(root,font=("Arial",12),bd=2)
text9=Entry(root,font=("Arial",12),bd=2)
text10=Entry(root,font=("Arial",12),bd=2)
text11=Entry(root,font=("Arial",12),bd=2, validate = "key", validatecommand=(vcmd, "%P"))
text12=Entry(root,font=("Arial",12),bd=2, validate = "key", validatecommand=(vcmd, "%P"))





dep_menu = OptionMenu(root, dep_var, "")
dep_menu.place(x=242,y=170,width=200,height=40)
type_menu = OptionMenu(root, type_var, *Flights_Data.keys())
type_menu.place(x=450,y=75,width=200,height=40)
route_menu = OptionMenu(root, route_var, "")
route_menu.place(x=450,y=170,width=200,height=40)



text1.place(x=242,y=75,width=200,height=40)
#text2.place(x=242,y=170,width=200,height=40)
text3.place(x=242,y=265,width=200,height=40)
text4.place(x=242,y=360,width=200,height=40)
text5.place(x=242,y=455,width=200,height=40)
text6.place(x=242,y=545,width=200,height=40)
text9.place(x=450,y=265,width=200,height=40)
text10.place(x=450,y=360,width=200,height=40)
text11.place(x=450,y=455,width=200,height=40)
text12.place(x=450,y=545,width=200,height=40)


text4.config(state = "readonly")
text10.config(state = "readonly")
type_var.set("Domestic lines")


text5.insert(0, "180")

text9.bind("<FocusOut>", lambda event: calculate_arrival())
text3.bind("<FocusOut>", lambda event: calculate_arrival())

root.mainloop()
