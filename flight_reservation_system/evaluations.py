class Evaluations:
    def __init__ (self,fullname,email,message,category):
        self.fullname=fullname
        self.email=email
        self.message=message
        self.category=category

    def data_dict(self):
       return{
           "fullname":self.fullname,
           "email":self.email,
           "message": self.message,
           "category":self.category,
       }
