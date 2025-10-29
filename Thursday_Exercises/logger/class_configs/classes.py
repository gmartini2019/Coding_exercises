from pydantic import BaseModel, validator
from typing import Optional
import datetime


class Log(BaseModel): 
    id : int
    user_id : Optional[str]
    creation_date : Optional[datetime.datetime]
    level : Optional[str]

class CREATE_log_input(BaseModel):
    id : int
    user_id : str
    creation_date : datetime.datetime
    level : str

    @validator('*', pre=True, always=True)
    def check_not_none(cls, v, field):
        if v is None:
            raise ValueError(f"{field.name} must not be None")
        return v

    class Config:
        example_schema = {
            "example" : {
                "id" : 19284,
                "user_id" : "gm23k",
                "creation_date" : "2024-10-10T14:30:00",
                "level" : "upper"
            }
        }

