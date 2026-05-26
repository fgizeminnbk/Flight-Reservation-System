
from tkinter import *
from tkinter import messagebox,ttk
from PIL import Image,ImageTk
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from travelGuide import TravelGuide




class TravelGuideGUI:
     def update_gui(self,event):
            country=self.combo.get()
            self.set_background(self.guide.country_image(country))
            self.list_frame.place(x=300,y=500,width=300,height=100)
            for widget in self.list_frame.winfo_children():
                widget.destroy()

            places=self.guide.places(country)
            
            for p in places:
                Button(self.list_frame,text=p,width=20,command=lambda place=p: self.show_place(place)).pack(pady=5)


     def show_place(self,place):
          img_path=self.guide.places_images(place)
          self.set_background(img_path)
     def set_background(self,path):
          image=Image.open(path)
          image=image.resize((600,600))
          self.photo=ImageTk.PhotoImage(image)
          self.bg_label.config(image=self.photo)
          self.bg_label.image=self.photo

          

     def __init__(self,root):
        self.root=root
        self.root.title("Flight Reservation System")
        self.root.geometry("600x600")

        self.guide=TravelGuide()

        self.bg_label=Label(root)
        self.bg_label.place(x=0,y=0,relwidth=1,relheight=1)

        image=Image.open("images/travelGuide_image.png")
        image=image.resize((600,600))
        self.photo=ImageTk.PhotoImage(image)
        self.bg_label.config(image=self.photo)
        self.combo=ttk.Combobox(root,values=["Turkiye","France","Italy"])
        self.combo.pack(pady=50)
        self.combo.bind("<<ComboboxSelected>>",self.update_gui)


        self.list_frame=Frame(root,bg="#FFFDD0")
  
if __name__=="__main__":
    root=Tk()
    app=TravelGuideGUI(root)
    root.mainloop()

