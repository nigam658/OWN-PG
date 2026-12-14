from sqlalchemy import (Column, Integer, String, DateTime, ForeignKey)
from app.utils.time import now_ist

from app.database import Base

class Building(Base):
    __tablename__ = "buildings"

    id = Column(Integer, primary_key=True)

    owner_id = Column(Integer, ForeignKey("owners.id"), nullable=False)

    name = Column(String(100), nullable=False)

    address = Column(String(255), nullable=False)

    city = Column(String(100), nullable=False)

    # Payment option 1
    upi_mobile_number_1 = Column(String(15), nullable=True)
     
    upi_account_name_1 = Column(String(150), nullable=True)
    
    upi_id_1 = Column(String(100), nullable=True)

    # Payment option 2
    upi_mobile_number_2 = Column(String(15), nullable=True)
    
    upi_account_name_2 = Column(String(150), nullable=True)
    
    upi_id_2 = Column(String(100), nullable=True)

    # WhatsApp group
    whatsapp_group_link = Column(String(500), nullable=True)

    created_at = Column(DateTime, default=now_ist, nullable=False)
    
    updated_at = Column(DateTime, default=now_ist, onupdate=now_ist, nullable=False)