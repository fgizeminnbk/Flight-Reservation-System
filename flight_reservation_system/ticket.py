class  Ticket:
    def __init__(self,ticket_id,fullname,gender,email,birthdate,flight_number,departure_city,destination_city,seat,
                 departure_date,departure_time
                 ):
        self.ticket_id=ticket_id #bunu ekledim
        self.flight_number=flight_number
        
        self.departure_city=departure_city
        self.destination_city=destination_city
        self.seat=seat
        self.departure_date=departure_date
        self.departure_time=departure_time
        self.fullname=fullname
        self.gender=gender
        self.email=email
        self.birthdate=birthdate
        
        

    def data_dict(self):
       return{
           "ticket_id": self.ticket_id,
           "fullname":self.fullname,
           "gender":self.gender,
           "email":self.email,
           "birthdate":self.birthdate,
           "flight_number":self.flight_number,
           
           "departure_city": self.departure_city,
           "destination_city": self.destination_city,
           "seat":self.seat,
           "departure_date":self.departure_date,
          "departure_time": self.departure_time,
           
       }


