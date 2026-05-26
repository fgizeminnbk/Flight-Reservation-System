
from pymongo import MongoClient

class LoginOperations:
    def __init__(self):
        self.client=MongoClient("mongodb://localhost:27017/")
        self.db=self.client["flightDB"]
        self.users=self.db["users"]

        self.users.create_index("email",unique=True)
    def add_user(self,user):
        try:
            self.users.insert_one(user.data_dict())
            return True
        except:
            return False
        
        
    def login_user(self,email,password):
        user=self.users.find_one ({
            "email": email,
            "password":password
        })
        if user:
            return user.get("role","user")
        return None
    
    def all_users(self):
        return list(self.users.find({},{"_id":0}))
    
    def deletePerson(self,email):
        result=self.users.delete_one({"email":email})
        return result.deleted_count>0
    def create_admin(self,name,email,phone,birthdate,password):
        admin_data={
            "fullname":name,
            "email":email,
            "phone":phone,
            "birthdate":birthdate,
            "password":password,
            "role":"admin"


        }
        if self.users.find_one({"email":email}):
            return False
        else:
             self.users.insert_one(admin_data)
             return True
    
     

        
        