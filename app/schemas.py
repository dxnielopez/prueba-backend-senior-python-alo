"""
Pydantic schemas.

Example schema below — feel free to modify, remove, or add more.
"""

from pydantic import BaseModel
from enum import Enum


class HealthResponse(BaseModel):
    status: str
    
class ProductType(str, Enum):
    PHONE = "PHONE"
    TWIST = "TWIST"
    CARD = "CARD"

# Request
class ApplicationRequest(BaseModel):
    amount: int
    monthly_income: int
    employment_months: int
    external_score: int
    product: ProductType

# Response
class ApplicationResponse(BaseModel):
    id: int
    decision: str
    reasons: list[str]