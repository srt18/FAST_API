from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, validator


class AddressBase(BaseModel):
    """Base fields shared by address schemas."""

    label: str = Field(..., max_length=255, description="Human friendly name for the address")
    street: Optional[str] = Field(
        None, max_length=255, description="Street and house number if available"
    )
    city: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=100)
    latitude: float = Field(
        ...,
        ge=-90.0,
        le=90.0,
        description="Latitude in decimal degrees, between -90 and 90",
    )
    longitude: float = Field(
        ...,
        ge=-180.0,
        le=180.0,
        description="Longitude in decimal degrees, between -180 and 180",
    )

    @validator("label")
    def label_must_not_be_empty(cls, v: str) -> str:  # noqa: D417
        if not v.strip():
            raise ValueError("label must not be empty")
        return v


class AddressCreate(AddressBase):
    """Schema for creating a new address."""

    pass


class AddressUpdate(BaseModel):
    """Schema for updating an address. All fields are optional."""

    label: Optional[str] = Field(None, max_length=255)
    street: Optional[str] = Field(None, max_length=255)
    city: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=100)
    latitude: Optional[float] = Field(None, ge=-90.0, le=90.0)
    longitude: Optional[float] = Field(None, ge=-180.0, le=180.0)

    @validator("label")
    def label_must_not_be_empty(cls, v: Optional[str]) -> Optional[str]:  # noqa: D417
        if v is not None and not v.strip():
            raise ValueError("label must not be empty")
        return v


class Address(AddressBase):
    """Response schema for an address."""

    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        # orm_mode = True
        from_attributes = True


class DistanceSearchResult(BaseModel):
    """Response schema for distance search results, including distance in kilometers."""

    address: Address
    distance_km: float

