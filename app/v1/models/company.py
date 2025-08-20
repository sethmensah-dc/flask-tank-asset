from datetime import datetime

from sqlalchemy import Column, Integer, String, Text, DateTime, Date, event
from app.v1.models.base import generate_company_id
from app.db import db

class Company(db.Model):
    __tablename__ = 'companies'

    id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(String(200), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    logo = Column(String(255), nullable=True)
    industry = Column(String(100))
    location_id = Column(String(200))
    established_date = Column(Date)
    created_at = Column(DateTime, default=datetime.utcnow)
    # website = Column(String(255), nullable=True)


    @classmethod
    def _before_insert(cls, mapper, connection, target):
        if not target.company_id:
            target.company_id = generate_company_id()


event.listen(Company, 'before_insert', Company._before_insert)



