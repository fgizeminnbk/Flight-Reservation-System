class Discount:
    def __inti__(self,email,value):
        self.email=email
        self.value=value

    def data_dict(self):
        return{
            "email":self.email,
            "value":self.value
        }