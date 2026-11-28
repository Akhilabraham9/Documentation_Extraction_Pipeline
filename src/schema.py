from decimal import Decimal
from typing import Annotated, Optional
from pydantic import BaseModel, BeforeValidator


def clean_number(v):
    """'1,676,976.00' / '10%' / 'INR 1,676,976.00' -> plain number string"""
    if isinstance(v, str):
        for junk in (",", "%", "INR", "$", "€", "£"):
            v = v.replace(junk, "")
        return v.strip()
    return v

Num = Annotated[Decimal, BeforeValidator(clean_number)]