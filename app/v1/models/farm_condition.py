from app.db import db
from datetime import datetime

class FarmEnvironmentalCondition(db.Model):
    __tablename__ = 'farm_environmental_conditions'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    farm_id = db.Column(db.String(200), db.ForeignKey('farms.id'), nullable=False)  # Foreign key to the Farm table
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)  # Timestamp of the data
    temperature = db.Column(db.Float, nullable=True)  # Temperature in Celsius
    humidity = db.Column(db.Float, nullable=True)  # Humidity percentage
    soil_moisture = db.Column(db.Float, nullable=True)  # Soil moisture percentage
    air_quality = db.Column(db.Float, nullable=True)  # Air quality index
    wind_speed = db.Column(db.Float, nullable=True)  # Wind speed in m/s
    rainfall = db.Column(db.Float, nullable=True)  # Rainfall in mm
    light_intensity = db.Column(db.Float, nullable=True)  # Light intensity in lux
    sensor_status = db.Column(db.String(50), nullable=True)  # Status of the sensor (e.g., "Active", "Inactive")

    # Relationship to the Farm model
    farm = db.relationship('Farm', backref=db.backref('environmental_conditions', lazy=True))

    def to_dict(self):
        return {
            'id': self.id,
            'farm_id': self.farm_id,
            'timestamp': self.timestamp,
            'temperature': self.temperature,
            'humidity': self.humidity,
            'soil_moisture': self.soil_moisture,
            'air_quality': self.air_quality,
            'wind_speed': self.wind_speed,
            'rainfall': self.rainfall,
            'light_intensity': self.light_intensity,
            'sensor_status': self.sensor_status
        }