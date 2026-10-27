from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.institution import InstitutionCreate, InstitutionRead, InstitutionUpdate
from app.services.institution_service import (
    create_institution,
    delete_institution,
    get_institution,
    list_institutions,
)

router = APIRouter(prefix="/institutions", tags=["institutions"])


@router.get("", response_model=list[InstitutionRead])
def read_institutions(db: Session = Depends(get_db)):
    return list_institutions(db)


@router.get("/{institution_id}", response_model=InstitutionRead)
def read_institution(institution_id: int, db: Session = Depends(get_db)):
    try:
        return get_institution(db, institution_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("", response_model=InstitutionRead, status_code=status.HTTP_201_CREATED)
def create_institution_route(payload: InstitutionCreate, db: Session = Depends(get_db)):
    return create_institution(db, payload)


@router.put("/{institution_id}", response_model=InstitutionRead)
def update_institution_route(institution_id: int, payload: InstitutionUpdate, db: Session = Depends(get_db)):
    try:
        institution = get_institution(db, institution_id)
        update_data = payload.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(institution, key, value)
        db.commit()
        db.refresh(institution)
        return institution
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.delete("/{institution_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_institution_route(institution_id: int, db: Session = Depends(get_db)):
    try:
        delete_institution(db, institution_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
