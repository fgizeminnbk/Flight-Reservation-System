from pymongo import MongoClient
class TicketOperations:
    def __init__(self):
        self.client=MongoClient("mongodb://localhost:27017/")
        self.db=self.client["flightDB"]
        self.tickets=self.db["tickets"]

    def add_ticket(self,ticket):
        try:
            self.tickets.insert_one(ticket)
            return True
        except Exception as e:
            print("db error",e)
            return False
        
    def all_tickets(self):
        return list(self.tickets.find({},{"_id":0}))
    
    
    def deleteTicket(self,ticket_id):
        clean_id=str(ticket_id).strip()
        result=self.tickets.delete_one({"ticket_id":clean_id})
       
        return result.deleted_count>0

        
    def getfullseats(self,flight_number):


        tickets=self.tickets.find(
            {"flight_number":flight_number},
            {"seat":1,"_id":0}
                                  ) 
        return [t.get("seat") for t in tickets if t .get("seat")]
    

    def assign_seat(self,ticket_id ,seat_no):
        
        result=self.tickets.update_one(
            {"ticket_id": ticket_id},
            {"$set":{"seat":seat_no}}
        )
        return result.modified_count >0
    
    def getticketbyemail(self,email):
        return list(self.tickets.find(
                     { "email":email},
                     {"_id":0}))
    
    def get_last_ticket_byemail(self,email):
        ticket=self.tickets.find_one(
             { "email":email},
                     {"_id":0},
                     sort=[("_id",-1)]
                     )
        return ticket
   


        
        
       
    

