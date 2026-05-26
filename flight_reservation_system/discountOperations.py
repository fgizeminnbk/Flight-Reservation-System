 
from pymongo import MongoClient
class DiscountOperations:
    def __init__(self):
        self.client=MongoClient("mongodb://localhost:27017/")
        self.db=self.client["flightDB"]
        self.discounts=self.db["discounts"]

    def set_discount(self,email,discount):
        self.discounts.update_one(
                {"email":email},
              {"$set":  {"discount":discount}},
              upsert=True
        )
    def get_discount(self,email):
        data=self.discounts.find_one({"email":email})
        return data["discount"] if data else 0

    def clear_discount(self,email):
        self.discounts.update_one(
                 {"email":email},
              {"$set":  {"discount":0}},
                
        )
        
