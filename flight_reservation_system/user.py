
class User:
    def __init__(self,fullname,email,phone,birthdate,password):
        self.fullname=fullname
        self.email=email
        self.phone=phone
        self.birthdate=birthdate
        self.password=password
        
    
    def data_dict(self): 
       return{
           "fullname":self.fullname,
           "email":self.email,
           "phone": self.phone,
           "birthdate":self.birthdate,
           "password": self.password,
            
           


       }
