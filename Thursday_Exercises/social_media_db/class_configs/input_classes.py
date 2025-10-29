from pydantic import BaseModel, validator
from typing import Optional
import datetime

class SQL_create_user(BaseModel):
    user_id : int
    email : str
    username : str
    created_at: datetime.datetime


    class Config:
        example_schema = {
            "example" : {
                "user_id" : 1,
                "email" : "some_email@domain.com",
                "username" : "some_user",
                "created_at" : "2024-10-10T14:30:00"
            }
        }

class SQL_create_friend(BaseModel):
    user_id_1 : int
    user_id_2 : int

    class Config:
        example_schema = {
            "example" : {
                "user_id_1" : 1,
                "user_id_2" : 2
            }
        }

class SQL_read_user(BaseModel):
    user_id : Optional[int] = None
    email : Optional[str] = None
    username : Optional[str] = None
    created_at: Optional[datetime.datetime] = None

class SQL_read_friend(BaseModel):
    user_id : Optional[int] = None
    