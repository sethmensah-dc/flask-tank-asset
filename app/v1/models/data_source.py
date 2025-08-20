from sqlalchemy import Column, Integer, String, Text, DateTime, Date, event
from sqlalchemy.orm import relationship
from app.db import db
from datetime import datetime

class DataConnectionType(db.Model):
    __tablename__ = 'data_connection_types'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    logo = Column(String(255), nullable=True)
    data_type = Column(String(255), nullable=True)
    file_format = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<DataConnectionType {self.name}>"