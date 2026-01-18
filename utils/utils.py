import math
from typing import Tuple
from functools import lru_cache


@lru_cache(maxsize=10000)
def haversine_distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371.0
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c


def calculate_bounding_box(lat: float, lon: float, distance_km: float) -> Tuple[float, float, float, float]:
    lat_delta = distance_km / 111.0  
    lon_delta = distance_km / (111.0 * math.cos(math.radians(lat)))
    
    return (
        lat - lat_delta,  
        lat + lat_delta,  
        lon - lon_delta,  
        lon + lon_delta   
    )


def validate_coordinates(lat: float, lon: float) -> bool:
    return -90 <= lat <= 90 and -180 <= lon <= 180
