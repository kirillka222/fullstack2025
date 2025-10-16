from datetime import datetime
from pydantic import BaseModel


class CreateUser(BaseModel):
    login: str
    password: str
