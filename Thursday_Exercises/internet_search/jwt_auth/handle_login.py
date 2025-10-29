from fastapi import FastAPI, APIRouter, Depends, HTTPException
from fastapi_jwt_auth import AuthJWT
from fastapi_jwt_auth.exceptions import AuthJWTException
from pydantic import BaseModel, BaseSettings

class Settings(BaseSettings):
    authjwt_secret_key : str = "Freddy"

class UserLogin(BaseModel):
    username: str
    password: str

fake_users_db = {
    "giulio": {
        "username": "giulio",
        "password": "Giulio02@",
    }
}