from logging import getLogger
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.config import get_settings
from app.db import Base, engine, get_db
from app.logging_config import configure_logging

configure_logging()
logger = getLogger(__name__)

settings = get_settings()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    version="1.0.0",
    description="A minimal address book API implemented with FastAPI and SQLite.",
)


DbDep = Annotated[Session, Depends(get_db)]


@app.middleware("http")
async def log_requests(request, call_next):  # type: ignore[no-untyped-def]
    """Log basic information about each request."""

    logger.info("Request: %s %s", request.method, request.url.path)
    response = await call_next(request)
    logger.info("Response: %s %s %s", request.method, request.url.path, response.status_code)
    return response


@app.get("/health", tags=["meta"])
def health_check() -> dict[str, str]:
    """Simple health check endpoint."""

    return {"status": "ok"}


@app.post(
    "/addresses",
    response_model=schemas.Address,
    status_code=status.HTTP_201_CREATED,
    tags=["addresses"],
)
def create_address(address_in: schemas.AddressCreate, db: DbDep) -> schemas.Address:
    """Create a new address."""

    logger.info("Creating address with label=%s", address_in.label)
    address = crud.create_address(db, address_in)
    return schemas.Address.from_orm(address)


@app.get("/addresses", response_model=list[schemas.Address], tags=["addresses"])
def list_all_addresses(
    db: DbDep,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
) -> list[schemas.Address]:
    """List all addresses with pagination."""

    addresses = crud.list_addresses(db, skip=skip, limit=limit)
    logger.info("Listed %d addresses", len(addresses))
    return [schemas.Address.from_orm(a) for a in addresses]


@app.get("/addresses/{address_id}", response_model=schemas.Address, tags=["addresses"])
def get_address(address_id: int, db: DbDep) -> schemas.Address:
    """Retrieve a single address by id."""

    address = crud.get_address(db, address_id)
    if not address:
        logger.warning("Address not found: id=%d", address_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Address not found"
        )
    return schemas.Address.from_orm(address)


@app.put("/addresses/{address_id}", response_model=schemas.Address, tags=["addresses"])
def update_address(
    address_id: int,
    address_in: schemas.AddressUpdate,
    db: DbDep,
) -> schemas.Address:
    """Update an existing address."""

    logger.info("Updating address id=%d", address_id)
    address = crud.update_address(db, address_id, address_in)
    if not address:
        logger.warning("Address not found for update: id=%d", address_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Address not found"
        )
    return schemas.Address.from_orm(address)


@app.delete(
    "/addresses/{address_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["addresses"],
)
def delete_address(address_id: int, db: DbDep) -> None:
    """Delete an address."""

    logger.info("Deleting address id=%d", address_id)
    deleted = crud.delete_address(db, address_id)
    if not deleted:
        logger.warning("Address not found for delete: id=%d", address_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Address not found"
        )


@app.get(
    "/addresses/nearby",
    response_model=list[schemas.DistanceSearchResult],
    tags=["search"],
)
def search_nearby_addresses(
    db: DbDep,
    latitude: float = Query(..., ge=-90.0, le=90.0),
    longitude: float = Query(..., ge=-180.0, le=180.0),
    max_distance_km: float = Query(
        5.0,
        gt=0,
        description="Maximum distance in kilometers from the given coordinate.",
    ),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
) -> list[schemas.DistanceSearchResult]:
    """Return addresses within max_distance_km of the given coordinate."""

    logger.info(
        "Searching nearby addresses at (%s, %s) within %skm", latitude, longitude, max_distance_km
    )
    return crud.search_addresses_within_distance(
        db=db,
        latitude=latitude,
        longitude=longitude,
        max_distance_km=max_distance_km,
        skip=skip,
        limit=limit,
    )


