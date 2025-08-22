# backend/schemas.py
from pydantic import BaseModel, Field

class Package(BaseModel):
    length: float = Field(..., gt=0)
    width:  float = Field(..., gt=0)
    height: float = Field(..., gt=0)
    weight: float = Field(..., gt=0)

class PredictResponse(BaseModel):
    optimized_box: str
    saved_co2: float
