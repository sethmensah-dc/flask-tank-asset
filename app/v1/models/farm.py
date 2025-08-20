import uuid
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Date, DateTime, ForeignKey, event
from sqlalchemy.orm import relationship

from app.db import db

class Farm(db.Model):
    __tablename__ = 'farms'
    
    id = Column(Text)
    farm_id = Column(String(200), primary_key=True, nullable=False)
    company_id = Column(String(200), ForeignKey('companies.company_id'))
    location_id = Column(Integer, ForeignKey('locations.location_id'))
    name = Column(String(100), nullable=False)
    description = Column(Text) 
    status = Column(String(50), nullable=False) # active, inactive, under construction
    created_at = Column(DateTime, default=datetime.utcnow)
    operational_since = Column(Date) # Date when the farm started operations
    location = relationship("Location", backref="farms")
    assets = relationship("Asset", backref="farm")
   
    def to_dict(self):  
        return {
            "id": self.farm_id,
            "company_id": self.company_id,
            "location_id": self.location_id,
            "name": self.name,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            "location": self.location.to_dict() if self.location else None
        }
    # Set farm_id before insert
    @classmethod
    def _before_insert(cls, mapper, connection, target):
        if not target.farm_id:
            unique_part = str(uuid.uuid4()).split('-')[0][:5].upper()
            target.farm_id = f"{target.company_id}-F-{unique_part}"
    

event.listen(Farm, 'before_insert', Farm._before_insert)

