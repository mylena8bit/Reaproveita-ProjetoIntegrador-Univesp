from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.destination import DestinationCreate, DestinationRead
from app.services.destination_service import create_destination, list_destinations

router = APIRouter(prefix="/destinations", tags=["destinations"])


@router.get("", response_model=list[DestinationRead])
def read_destinations(db: Session = Depends(get_db)):
    return list_destinations(db)


@router.post("", response_model=DestinationRead, status_code=status.HTTP_201_CREATED)
def create_destination_route(payload: DestinationCreate, db: Session = Depends(get_db)):
    try:
        return create_destination(db, payload)
    except ValueError as exc:
        detail = str(exc)
        code = status.HTTP_400_BAD_REQUEST
        if "não encontrada" in detail.lower():
            code = status.HTTP_404_NOT_FOUND
        raise HTTPException(status_code=code, detail=detail) from exc
