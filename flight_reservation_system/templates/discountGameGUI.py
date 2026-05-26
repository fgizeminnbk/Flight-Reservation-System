from tkinter import *
import random
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from discountOperations import DiscountOperations
current_user_email=sys.argv[1] if len (sys.argv)>1 else None
class DiscountGameGUI:
    def  __init__(self,root):
        self.root=root
        self.root.title("Box Game")
        self.root.geometry("300x300")
        self.discount_db=DiscountOperations()
        self.played=False
        self.discounts=[5,10,20,50]
        random.shuffle(self.discounts)

        self.label=Label(root,text="Choose a box!",font=("Arial",16))
        self.label.pack(pady=20)
        self.create_buttons()
    def create_buttons(self):
        frame=Frame(self.root)
        frame.pack()
        self.buttons=[]

        for i in range(4):
            btn=Button(
                frame,
                text=f"🎁 Box {i+1}",
                width=12,
                height=2,
                command=lambda i=i :self.reveal_discount(i)

            )
            btn.grid(row=i//2,column=i%2,padx=10,pady=10)
            self.buttons.append(btn)
    def reveal_discount(self,index):
        if self.played:
            return
        self.played=True
     
    
        discount=self.discounts[index]
        if current_user_email:
            self.discount_db.set_discount(current_user_email,discount)
        self.label.config(text=f"🎉 You won %{discount} discount!!")
        for btn in self.buttons:
            btn.config(state=DISABLED)
if __name__ == "__main__":
     root=Tk()
     app=DiscountGameGUI(root)
     root.mainloop()


    
     

    