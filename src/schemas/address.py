from pydantic import BaseModel
from pydantic_extra_types.phone_numbers import PhoneNumber


class CleanPhoneNumber(PhoneNumber):
    # Custom validator class for cleaner representation of phone number
    phone_format = 'E164'


class AddressModel(BaseModel):
    phone: CleanPhoneNumber
    address: str
