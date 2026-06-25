from pydantic import BaseModel

class AlertCreate(BaseModel):
    latitude: float
    longitude: float
    accident_type: str