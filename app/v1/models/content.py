from sqlalchemy import Column, Integer, String, Text
from app.db import db

class Content(db.Model):
    __tablename__ = 'contents'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)