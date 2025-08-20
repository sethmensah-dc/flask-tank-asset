from datetime import datetime, timedelta
import uuid
from random import randint  

from sqlalchemy import (
    Column, Integer, String, Text, ForeignKey, Date, Float, DateTime, event)
from sqlalchemy.orm import relationship
from app.db import db


class Asset(db.Model):
    __tablename__ = 'assets'
    
    id = Column(Text, autoincrement=True)
    asset_id = Column(String(200), primary_key=True, nullable=False)
    company_id = Column(String(200), ForeignKey('companies.company_id'))
    location_id = Column(Integer, ForeignKey('locations.location_id'))
    farm_id = Column(String(200), ForeignKey('farms.farm_id'), nullable=True)  # Optional farm association
    name = Column(String(100), nullable=False)
    asset_type_id = Column(Integer, ForeignKey('asset_types.id'))
    description = Column(Text)
    installation_date = Column(String(50), default=datetime.utcnow)
    manufactured_date = Column(String(50), default=datetime.utcnow)
    commission_date = Column(String(50), default=datetime.utcnow)
    decommission_date = Column(String(50), default=datetime.utcnow)
    status = Column(String(50), nullable=False)
    created_at = Column(String(50), default=datetime.utcnow)
    latitude = Column(Float)  # Optional coordinates
    longitude = Column(Float)  # Optional coordinates
    health = Column(Integer, default=lambda: randint(0, 100))
    
    # For tank-specific properties
    capacity = Column(Float)  # in barrels
    model_id = Column(String(100))
    current_volume = Column(Float)
    diameter = Column(Float)
    height = Column(Float)
    material_id = Column(Integer, ForeignKey('materials.id'))
    content_id = Column(Integer, ForeignKey('contents.id'))
    
    # Add relationships
    company = relationship("Company", backref="assets")
    location = relationship("Location", backref="assets")
    asset_type = relationship("AssetType", backref="assets")
    material = relationship("Material", backref="assets")
    content = relationship("Content", backref="assets")
    events = relationship("AssetEvents", backref="asset")
    asset_sensor_data = relationship("AssetSensorData", backref="asset")

    # Set asset_id before insert
    @classmethod
    def _before_insert(cls, mapper, connection, target):
        if not target.asset_id:
            unique_part = str(uuid.uuid4()).split('-')[0][:5].upper()
            target.asset_id = f"{target.farm_id}-A-{unique_part}"


event.listen(Asset, 'before_insert', Asset._before_insert)


