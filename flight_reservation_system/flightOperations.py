
from pymongo import MongoClient
class FlightOperations:
    def __init__(self):
        self.client=MongoClient("mongodb://localhost:27017/")
        self.db=self.client["flightDB"]
        self.flights=self.db["flights"]

    def add_flight(self,flight):
        try:
            self.flights.insert_one(flight.data_dict())
            return True
        except:
            return False
        
    def all_flights(self):
        return list(self.flights.find({},{"_id":0}))
    
    def deleteFlight(self,flight_number):
        result=self.flights.delete_one({"flight_number":flight_number})
        return result.deleted_count>0
    

