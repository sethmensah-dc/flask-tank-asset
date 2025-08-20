from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, ForeignKey, Date, DateTime
from sqlalchemy.orm import relationship
from app.db import db


class AssetEvents(db.Model):
    __tablename__ = 'asset_events'
    event_id = Column(String(200), primary_key=True)
    asset_id = Column(String(200), ForeignKey('assets.asset_id'))
    title = db.Column(db.String(120), nullable=False)
    event_type_id = Column(String(30), ForeignKey('event_types.id'))
    start_date = Column(String(50), default=datetime.utcnow)
    end_date = Column(String(50), default=datetime.utcnow)
    event_status = Column(String(50), nullable=False)
    description = Column(Text)
    performed_by = Column(String(100))
    created_at = Column(String(50), default=datetime.utcnow)
    cost = Column(String(50))
    # timestamp = Column(DateTime, default=datetime.utcnow)

      # Add relationship to EventType
    event_type = relationship("EventType", backref="events")
    
    def to_dict():
        return {
            'event_id': self.event_id,
            'asset_id': self.asset_id,
            'title': self.title,
            'event_type_id': self.event_type_id,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'event_status': self.event_status,
            'description': self.description,
            'performed_by': self.performed_by,
            'created_at': self.created_at
        }