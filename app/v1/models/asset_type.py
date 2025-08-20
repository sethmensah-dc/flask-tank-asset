from sqlalchemy import Column, Integer, String, Text
from app.db import db


class AssetType(db.Model):
    __tablename__ = 'asset_types'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    code = db.Column(db.String(10), nullable=True) 
