from sqlalchemy import Column, Integer, String, Text, DateTime, Date, event, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db import db
from datetime import datetime



class AssetSensorData(db.Model):
    __tablename__ = 'asset_sensor_data'
    
    id = db.Column(db.Integer, primary_key=True)
    asset_id = db.Column(db.Integer, db.ForeignKey('assets.asset_id'))  # Link to Asset
    sensor_type = db.Column(db.String(50))  # e.g., 'temperature', 'pressure'
    value = db.Column(db.Float)  # Current sensor value
    unit = db.Column(db.String(20))  # Unit of measurement (e.g., 'Celsius', 'PSI')
    last_updated = db.Column(db.DateTime, default=db.func.current_timestamp())