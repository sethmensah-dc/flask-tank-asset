from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime

from app.db import db

class AssetRelationship(db.Model):
    __tablename__ = 'asset_relationships'
    id = Column(Integer, primary_key=True, autoincrement=True)
    parent_asset_id = Column(String(200))
    connected_asset_id = Column(String(200))
    created_at = Column(String(50), default=datetime.utcnow)