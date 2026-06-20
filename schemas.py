from pydantic import BaseModel, Field, ConfigDict, StringConstraints
from datetime import datetime
from typing import Optional, Annotated
from decimal import Decimal

class WalletCreate(BaseModel):
    balance : Optional[Decimal] = 0.00
    user_id : int

class WalletOut(BaseModel):
    balance : Decimal

class UserCreate(BaseModel):
    Name : str
    Age : int = Field(ge=14)
    Pin : Annotated[str, StringConstraints(pattern=r"\d{4}$")]
    Contact : Annotated[str, StringConstraints(pattern=r"^[6-9]\d{9}$")]

class UserOut(BaseModel):
    Name : str
    Age : int
    wallet : WalletOut
    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    Contact : Annotated[str, StringConstraints(pattern=r"^[6-9]\d{9}$")]
    Pin : Annotated[str, StringConstraints(pattern=r"\d{4}$")]

class UserUpdate(BaseModel):
    Name : str
    Age : int = Field(ge=14)
    
class TransactionCreate(BaseModel):
    amt : Decimal = Field(decimal_places=2, gt=0)

class TransactionOut(TransactionCreate):
    tran_time : datetime
    model_config = ConfigDict(from_attributes= True)
    type : str

class Token(BaseModel):
    access_token : str
    token_type : str

class TokenData(BaseModel):
    UID : Optional[int] = None
    