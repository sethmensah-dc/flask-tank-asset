from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey

from app.db import db

class CompanyContact(db.Model):
    __tablename__ = 'company_contacts'

    id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(String(200), ForeignKey('companies.company_id'))
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
