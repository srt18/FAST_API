from collections.abc import Sequence
from typing import Optional

from sqlalchemy.orm import Session

from app import models, schemas
from app.geo import distance_km


def create_address(db: Session, address_in: schemas.AddressCreate) -> models.Address:
    """Create and persist a new address."""

    db_address = models.Address(**address_in.dict())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address


def get_address(db: Session, address_id: int) -> Optional[models.Address]:
    """Retrieve a single address by id."""

    return db.query(models.Address).filter(models.Address.id == address_id).first()


def list_addresses(db: Session, skip: int = 0, limit: int = 100) -> Sequence[models.Address]:
    """List addresses with pagination."""

    return db.query(models.Address).offset(skip).limit(limit).all()


def update_address(
    db: Session, address_id: int, address_in: schemas.AddressUpdate
) -> Optional[models.Address]:
    """Update an existing address."""

    db_address = get_address(db, address_id)
    if not db_address:
        return None

    update_data = address_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_address, field, value)

    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address


def delete_address(db: Session, address_id: int) -> bool:
    """Delete an address and return whether it existed."""

    db_address = get_address(db, address_id)
    if not db_address:
        return False
    db.delete(db_address)
    db.commit()
    return True


def search_addresses_within_distance(
    db: Session,
    latitude: float,
    longitude: float,
    max_distance_km: float,
    skip: int = 0,
    limit: int = 100,
) -> list[schemas.DistanceSearchResult]:
    """Return addresses within `max_distance_km` of the given coordinate."""

    # Simple implementation: compute distance in Python for now.
    # For larger datasets, you would push this down to the database or use a spatial index.
    results: list[schemas.DistanceSearchResult] = []
    addresses = list_addresses(db, skip=skip, limit=limit)

    for addr in addresses:
        d = distance_km(latitude, longitude, addr.latitude, addr.longitude)
        if d <= max_distance_km:
            results.append(
                schemas.DistanceSearchResult(
                    address=schemas.Address.from_orm(addr),
                    distance_km=round(d, 3),
                )
            )

    # Sort by distance ascending for usability.
    results.sort(key=lambda r: r.distance_km)
    return results

