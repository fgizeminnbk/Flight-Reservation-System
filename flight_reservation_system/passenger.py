from user import User

class Passenger(User):
    def __init__(self,fullname,email,phone,birthdate,password):
        super().__init__(fullname,email,phone,birthdate,password)
        self.role="user"


    def data_dict(self):
        data= super().data_dict()
        data["role"]=self.role
        return data