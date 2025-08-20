from pydantic import BaseModel
from typing import Optional

class AssetInfo(BaseModel):
    asset_id: str
    name: str
    type: Optional[str]
    capacity: Optional[float]
    diameter: Optional[float]
    height: Optional[float]
    material: Optional[str]
    content: Optional[str]
    location: Optional[str]
    installation_date: Optional[str]
    manufactured_date: Optional[str]
    status: str
    latitude: Optional[float]
    longitude: Optional[float]

class FarmDetailResponse(BaseModel):
    farm_id: str
    name: str
    status: str
    description: Optional[str]
    company: Optional[str]
    company_logo: Optional[str]  # Could be a Base64 string or a URL
    location: Optional[str]
    assets: list[AssetInfo]
