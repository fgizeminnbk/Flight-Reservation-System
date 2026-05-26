

class TravelGuide:
    def places(self,country):
        item={
            "Turkiye":["Ayasofya","Topkapi Palace","Cappadocia"],
            "France":["Eiffel Tower","Louvre","Notre Dame"],
            "Italy":["Colosseum","Trevi Fountain","Venice"]

        }
        return item.get(country,[])

    def country_image(self,country):
        images={
            "France":"images/france_image.webp",
            "Turkiye":"images/turkiye_image.jpg",
            "Italy":"images/italy_image.jpg"

        }
        return images.get(country,"images/travelGuide_image.png")
    

    def places_images(self,place):
        return {
            "Eiffel Tower":"images/eiffel_image.jpg",
            "Louvre" :"images/louvre_image.jpg",
            "Ayasofya" :"images/ayasofyaa_image.jpg",
            "Colosseum" :"images/colosseum_imaage.jpg",
             "Cappadocia" :"images/kapadokya_image.jpg",
              "Notre Dame" :"images/notredame_image.jpg",
               "Topkapi Palace" :"images/topkapi_image.jpg",
                "Venice" :"images/venice_image.jpg",
                 "Trevi Fountain" :"images/trevi_image.jpg",
            

        }.get(place,"images/travelGuide_image.png")