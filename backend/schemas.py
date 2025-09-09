from pydantic import BaseModel
from datetime import datetime
from typing import List

class AlertBase(BaseModel):
    message: str
    location: str
    time: datetime

class AlertCreate(AlertBase):
    pass

class Alert(AlertBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True

class UserBase(BaseModel):
    name: str
    band_id: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    alerts: List[Alert] = []

    class Config:
        orm_mode = True
