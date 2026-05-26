
class Flight:
    def __init__(self,flight_number,aircraft_type,departure_city,destination_city,
                 departure_date,departure_time,arrival_date,arrival_time,total_capacity,ticket_price,duration,
                 stopovers):
        self.flight_number=flight_number
        self.aircraft_type=aircraft_type
        self.departure_city=departure_city
        self.destination_city=destination_city
        self.departure_date=departure_date
        self.departure_time=departure_time
        self.arrival_date=arrival_date
        self.arrival_time=arrival_time
        self.total_capacity=total_capacity
        self.ticket_price=ticket_price
        self.duration=duration
        self.stopovers=stopovers

    def data_dict(self):
       return{
           "flight_number":self.flight_number,
           "aircraft_type":self.aircraft_type,
           "departure_city": self.departure_city,
           "destination_city": self.destination_city,
           "departure_date":self.departure_date,
          "departure_time": self.departure_time,
           "arrival_date": self.arrival_date,
            "arrival_time":self.arrival_time,
            "total_capacity":self.total_capacity,
            "ticket_price":self.ticket_price,
            "duration": self.duration,
            "stopovers":self.stopovers
       }


