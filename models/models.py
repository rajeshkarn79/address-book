from sqlalchemy import Column, Integer, String, Float, Index
from db.database import Base


class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    address_line = Column(String(300), nullable=False, index=True)
    city = Column(String(100), nullable=False, index=True)
    state = Column(String(100), nullable=True, index=True)
    country = Column(String(100), nullable=False, default="India", index=True)
    pincode = Column(String(20), nullable=True, index=True)
    latitude = Column(Float, nullable=False, index=True)
    longitude = Column(Float, nullable=False, index=True)
    
    __table_args__ = (
        Index('idx_lat_lon', 'latitude', 'longitude'),
        Index('idx_city_country', 'city', 'country'),
    )
