from datetime import datetime
from pydantic import BaseModel


class CreateSpend(BaseModel):
    quantity: float
    data: datetime
    spend_type: str
    category: str

class CreateRecord(BaseModel):
    quantity: float
    data: datetime
    spend_type: str
    category: str
