from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from evaluationOperations import EvaluationOperations
from evaluations import Evaluations
db=EvaluationOperations()
def addEvalution():
    evaluation=Evaluations(
        text1.get(),
        text2.get(),
        text3.get(),
        selected.get()
        

    )
    db.add_evaluation(evaluation)

root=Tk()
root.title("Flight Reservation System")
root.geometry("600x600")
root.resizable(False,False)
root.config(bg="#EAEAEA")
frame=Frame(root,bg="#3F4A54",bd=0)

frame.place(x=475,y=390,width=420,height=262)
def send():
    print("send")
def close_window():
    print("exit")
def cancel_window():
   root.destroy()

evaluationForm_image=Image.open("images/evulationForm_image.png")

evaluationForm_image=evaluationForm_image.resize((600,600))

evaluationForm_photo=ImageTk.PhotoImage(evaluationForm_image)

image_label= Label(
  
   root,
    image=evaluationForm_photo,
    
    bd=0
)
image_label.place(x=0,y=0)


btn_font=("Arial",13)
btn_bg="#041C4A"
btn_fg="white"
btn_active="#1E5ED8"

def create_sidebar_button(text,command,x,y,active=False):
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
create_sidebar_button("Send Feedback",addEvalution,370,530)
create_sidebar_button("❌",close_window,500,20)
create_sidebar_button("Cancel",cancel_window,20,530)

text1=Entry(root,font=("Arial",12),bd=2)
text2=Entry(root,font=("Arial",12),bd=2)
text3=Entry(root,font=("Arial",12),bd=2)


text1.place(x=20,y=160,width=280,height=45)
text2.place(x=310,y=160,width=280,height=45)
text3.place(x=22,y=250,width=560,height=140)


selected=StringVar()
Radiobutton(
    root,
    text="Suggestion",
    font=("Arial",15),
     value="Suggestion",
    
    variable=selected,
    selectcolor="lightgreen",

).place(x=26,y=450)
Radiobutton(
    root,
    text="Complaint",
    font=("Arial",15),
  value="Complaint",
    variable=selected,
    selectcolor="lightgreen",

).place(x=230,y=450)
Radiobutton(
    root,
    text="Request",
    font=("Arial",15),
value="Request",
    variable=selected,
    selectcolor="lightgreen",

).place(x=420,y=450)

root.mainloop()