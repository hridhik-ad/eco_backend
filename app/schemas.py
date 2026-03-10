from beanie import PydanticObjectId
from fastapi_users import schemas
from pydantic import BaseModel
from typing import List, Dict


# --- User Schemas (Required by fastapi-users) ---


class UserRead(schemas.BaseUser[PydanticObjectId]):
    pass


class UserCreate(schemas.BaseUserCreate):
    pass


class UserUpdate(schemas.BaseUserUpdate):
    pass


# --- Custom Response Schemas ---


class TrendsResponse(BaseModel):
    nitrogen: List[float]
    ec: List[float]


class AnalysisResponse(BaseModel):
    healthScore: int
    isOrganic: bool
    metrics: Dict[str, str]
