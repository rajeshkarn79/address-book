from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete as sql_delete, and_
from typing import List, Optional
from models.models import Address
from utils.utils import haversine_distance_km, calculate_bounding_box


async def create_address(db: AsyncSession, payload) -> Address:
    address = Address(**payload.model_dump())
    db.add(address)
    await db.commit()
    await db.refresh(address)
    return address


async def get_address(db: AsyncSession, address_id: int) -> Optional[Address]:
    result = await db.execute(
        select(Address).where(Address.id == address_id)
    )
    return result.scalar_one_or_none()


async def get_all_addresses(db: AsyncSession, limit: Optional[int] = None, offset: int = 0) -> List[Address]:
    query = select(Address).order_by(Address.id.desc())
    
    if limit:
        query = query.limit(limit).offset(offset)
    
    result = await db.execute(query)
    return result.scalars().all()


async def update_address(db: AsyncSession, address_id: int, payload) -> Optional[Address]:
    address = await get_address(db, address_id)
    if not address:
        return None

    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(address, key, value)

    await db.commit()
    await db.refresh(address)
    return address


async def delete_address(db: AsyncSession, address_id: int) -> bool:
    result = await db.execute(
        sql_delete(Address).where(Address.id == address_id)
    )
    await db.commit()
    return result.rowcount > 0


async def nearby_addresses(db: AsyncSession, lat: float, lon: float, distance_km: float) -> List[Address]:
    min_lat, max_lat, min_lon, max_lon = calculate_bounding_box(lat, lon, distance_km)
    result = await db.execute(
        select(Address).where(
            and_(
                Address.latitude.between(min_lat, max_lat),
                Address.longitude.between(min_lon, max_lon)
            )
        )
    )
    
    candidates = result.scalars().all()
    
    nearby = [
        addr for addr in candidates
        if haversine_distance_km(lat, lon, addr.latitude, addr.longitude) <= distance_km
    ]
    
    return nearby


async def search_by_city(db: AsyncSession, city: str) -> List[Address]:
    result = await db.execute(
        select(Address).where(Address.city.ilike(f"%{city}%"))
    )
    return result.scalars().all()


async def bulk_create_addresses(db: AsyncSession, payloads: List) -> List[Address]:
    addresses = [Address(**payload.model_dump()) for payload in payloads]
    db.add_all(addresses)
    await db.commit()
    
    for address in addresses:
        await db.refresh(address)
    
    return addresses


async def get_address_count(db: AsyncSession) -> int:
    from sqlalchemy import func
    result = await db.execute(select(func.count(Address.id)))
    return result.scalar_one()
