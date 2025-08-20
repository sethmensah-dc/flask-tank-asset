class Farm_Request:

    def __init__(
        self,
        name: str,
        location_name: str,
        description: str,
        longitude: float,
        latitude: float,
        city: str,
        country: str,
        address: str,
        farm_id: int,
        location_id: int,
        company_id: int
    ):
        self.name = name
        self.location_name = location_name
        self.description = description
        self.longitude = longitude
        self.latitude = latitude
        self.city = city
        self.country = country
        self.address = address
        self.farm_id = farm_id
        self.location_id = location_id
        self.company_id = company_id

    def get_Location(self):
       return {
            'location_id': self.location_id,
            'name': self.location_name,
            'address': self.address,
            'city': self.city,
            'country': self.country,
            'latitude': self.latitude,
            'longitude': self.longitude
        }

    def get_Location_save(self):
       return {
           
            'name': self.location_name,
            'address': self.address,
            'city': self.city,
            'country': self.country,
            'latitude': self.latitude,
            'longitude': self.longitude
        }

    def get_farm(self):
       return {
          "id": self.farm_id,
            "company_id": self.company_id,
            "location_id": self.location_id,
            "name": self.name,
            "description": self.description,
            "status": "active"   
        }

    def get_farm_save(self):
       return {"company_id": self.company_id,
            "location_id": self.location_id,
            "name": self.name,
            "description": self.description,
            "status": "active"   
        }

    def to_location_farm(self):
        return {
            "location": self.get_Location(),
            "farm": self.get_farm()
        }
