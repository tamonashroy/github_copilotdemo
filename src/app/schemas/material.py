"""Pydantic v2 schemas for material responses."""
from __future__ import annotations

from pydantic import BaseModel, Field, field_validator
from pydantic import ConfigDict
from typing import List


REGIONS = {'APAC', 'EMEA', 'AMER'}


class MaterialOut(BaseModel):
    """Outgoing schema for a Material."""

    model_config = ConfigDict(from_attributes=True)

    material_number: str = Field(..., max_length=32, description='Primary material number')
    name: str = Field(..., max_length=255)
    region: str = Field(...)

    @field_validator('region')
    @classmethod
    def validate_region(cls, value: str) -> str:
        if value not in REGIONS:
            raise ValueError(f'Invalid region: {value}; expected one of {sorted(REGIONS)}')
        return value


class MaterialListResponse(BaseModel):
    """Standard response for list endpoints."""

    model_config = ConfigDict(from_attributes=True)

    total_count: int
    items: List[MaterialOut]
