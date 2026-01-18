from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Optional


class AddressBase(BaseModel):
    address_line: str = Field(..., min_length=5, max_length=300, description="Full address line")
    city: str = Field(..., min_length=2, max_length=100, description="City name")
    state: Optional[str] = Field(default=None, max_length=100, description="State/Province")
    country: str = Field(default="India", max_length=100, description="Country name")
    pincode: Optional[str] = Field(default=None, max_length=20, description="Postal/ZIP code")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate")


class AddressCreate(AddressBase):    
    @field_validator('address_line', 'city')
    @classmethod
    def strip_whitespace(cls, v: str) -> str:
        return v.strip() if v else v
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "address_line": "123 Main Street, Downtown",
                "city": "Mumbai",
                "state": "Maharashtra",
                "country": "India",
                "pincode": "400001",
                "latitude": 19.0760,
                "longitude": 72.8777
            }
        }
    )


class AddressUpdate(BaseModel):
    address_line: Optional[str] = Field(default=None, min_length=5, max_length=300)
    city: Optional[str] = Field(default=None, min_length=2, max_length=100)
    state: Optional[str] = Field(default=None, max_length=100)
    country: Optional[str] = Field(default=None, max_length=100)
    pincode: Optional[str] = Field(default=None, max_length=20)
    latitude: Optional[float] = Field(default=None, ge=-90, le=90)
    longitude: Optional[float] = Field(default=None, ge=-180, le=180)
    
    @field_validator('address_line', 'city')
    @classmethod
    def strip_whitespace(cls, v: Optional[str]) -> Optional[str]:
        return v.strip() if v else v


class AddressOut(AddressBase):
    id: int = Field(..., description="Unique address ID")
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "address_line": "123 Main Street, Downtown",
                "city": "Mumbai",
                "state": "Maharashtra",
                "country": "India",
                "pincode": "400001",
                "latitude": 19.0760,
                "longitude": 72.8777
            }
        }
    )


class NearbySearch(BaseModel):
    latitude: float = Field(..., ge=-90, le=90, description="Search center latitude")
    longitude: float = Field(..., ge=-180, le=180, description="Search center longitude")
    distance_km: float = Field(..., gt=0, le=1500, description="Search radius in kilometers")
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "latitude": 19.0760,
                "longitude": 72.8777,
                "distance_km": 5.0
            }
        }
    )
