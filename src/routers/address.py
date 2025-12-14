from fastapi import APIRouter, HTTPException

from db.redis import redis_client
from schemas.address import AddressModel


router = APIRouter(prefix='/address', tags=['address'])


@router.get('/{phone}', response_model=AddressModel)
def get_address(phone: str):
    # Get existing data
    address = redis_client.get(phone)

    if not address:
        raise HTTPException(status_code=404)

    return AddressModel(phone=phone, address=address)


@router.post('/', status_code=201)
def create_address(phone: str, address: str):
    # Post new data
    redis_client.set(phone, address)
    return


@router.put('/{phone}', status_code=200)
def update_address(phone: str, address: str):
    # Update existing data
    address_cached = redis_client.get(phone)

    if not address_cached:
        raise HTTPException(status_code=404)

    redis_client.set(phone, address)
    return


@router.delete('/{phone}', status_code=204)
def delete_address(phone: str):
    # Delete existing data
    address = redis_client.get(phone)

    if not address:
        raise HTTPException(status_code=404)

    redis_client.delete(phone)
    return
