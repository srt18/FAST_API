from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from app.db import Base


class Address(Base):
    """SQLAlchemy model for storing address information."""

    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)
    label = Column(String(255), nullable=False, index=True)
    street = Column(String(255), nullable=True)
    city = Column(String(100), nullable=True, index=True)
    country = Column(String(100), nullable=True, index=True)
    latitude = Column(Float, nullable=False, index=True)
    longitude = Column(Float, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

