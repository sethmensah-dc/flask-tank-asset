from sqlalchemy import Column, Integer, String, Text

from app.db import db

class EventType(db.Model):
    __tablename__ = 'event_types'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description
        }