

class PriceCalculator:
    def __init__(self,base_price):
        self.base_price=base_price
        self.discount=0
        
    def set_discount(self,discount):
        self.discount=discount


    def calculate_price(self,base_price,ticket_class,discount=0,useDiscount=False):
        if ticket_class=="business":
            price=base_price*2
        else:
            price=base_price
        if useDiscount:
            price=price*(price-discount/100)
        return int(price)

    