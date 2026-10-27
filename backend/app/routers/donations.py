from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.donation import DonationCreate, DonationRead, DonationUpdate
from app.services.donation_service import (
    create_donation,
    delete_donation,
    get_donation,
    list_donations,
)

router = APIRouter(prefix="/donations", tags=["donations"])


@router.get("", response_model=list[DonationRead])
def read_donations(db: Session = Depends(get_db)):
    return list_donations(db)


@router.get("/{donation_id}", response_model=DonationRead)
def read_donation(donation_id: int, db: Session = Depends(get_db)):
    try:
        return get_donation(db, donation_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("", response_model=DonationRead, status_code=status.HTTP_201_CREATED)
def create_donation_route(payload: DonationCreate, db: Session = Depends(get_db)):
    return create_donation(db, payload)


@router.put("/{donation_id}", response_model=DonationRead)
def update_donation_route(donation_id: int, payload: DonationUpdate, db: Session = Depends(get_db)):
    try:
        donation = get_donation(db, donation_id)
        update_data = payload.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(donation, key, value)
        db.commit()
        db.refresh(donation)
        return donation
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.delete("/{donation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_donation_route(donation_id: int, db: Session = Depends(get_db)):
    try:
        delete_donation(db, donation_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
