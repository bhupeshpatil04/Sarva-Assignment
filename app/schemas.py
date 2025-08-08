from pydantic import BaseModel, Field
from typing import Optional, Dict
from datetime import date

class WheelSpecificationCreate(BaseModel):
    formNumber: str = Field(..., alias="formNumber")
    submittedBy: Optional[str] = Field(None, alias="submittedBy")
    submittedDate: Optional[date] = Field(None, alias="submittedDate")
    fields: Dict[str, object]

class WheelSpecificationResponse(BaseModel):
    id: int
    formNumber: str
    submittedBy: Optional[str]
    submittedDate: Optional[date]
    fields: Dict[str, object]

    class Config:
        orm_mode = True
