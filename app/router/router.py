from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import logging

from db.database import AsyncSessionLocal
from models.schemas import AddressCreate, AddressUpdate, AddressOut, NearbySearch
import app.service.services as services

logger = logging.getLogger("address_book_api")

router = APIRouter(prefix="/addresses", tags=["Addresses"])


async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


@router.post("", response_model=AddressOut, status_code=status.HTTP_201_CREATED)
async def create_address(payload: AddressCreate, db: AsyncSession = Depends(get_db)):
    logger.info("Creating new address in city=%s", payload.city)
    return await services.create_address(db, payload)


@router.get("", response_model=List[AddressOut])
async def list_addresses(db: AsyncSession = Depends(get_db)):
    logger.info("Fetching all addresses")
    return await services.get_all_addresses(db)


@router.get("/{address_id}", response_model=AddressOut)
async def get_address(address_id: int, db: AsyncSession = Depends(get_db)):
    address = await services.get_address(db, address_id)
    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Address with id {address_id} not found"
        )
    return address


@router.put("/{address_id}", response_model=AddressOut)
async def update_address(address_id: int, payload: AddressUpdate, db: AsyncSession = Depends(get_db)):
    logger.info("Updating address_id=%s", address_id)
    address = await services.update_address(db, address_id, payload)
    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Address with id {address_id} not found"
        )
    return address


@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_address(address_id: int, db: AsyncSession = Depends(get_db)):
    logger.info("Deleting address_id=%s", address_id)
    deleted = await services.delete_address(db, address_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Address with id {address_id} not found"
        )
    return None


@router.post("/nearby", response_model=List[AddressOut])
async def nearby_search(payload: NearbySearch, db: AsyncSession = Depends(get_db)):
    logger.info("Nearby search lat=%s lon=%s dist=%sKM", 
                payload.latitude, payload.longitude, payload.distance_km)
    return await services.nearby_addresses(db, payload.latitude, payload.longitude, payload.distance_km)


@router.post("/bulk", response_model=List[AddressOut], status_code=status.HTTP_201_CREATED)
async def bulk_create_addresses(payloads: List[AddressCreate], db: AsyncSession = Depends(get_db)):
    logger.info("Bulk creating %d addresses", len(payloads))
    return await services.bulk_create_addresses(db, payloads)
