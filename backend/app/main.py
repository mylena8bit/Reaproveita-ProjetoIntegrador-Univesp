from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app import database
from app.core.config import get_settings
from app.models.donation import Donation, DonationStatus
from app.models.institution import Institution
from app.routers.dashboard import router as dashboard_router
from app.routers.destinations import router as destinations_router
from app.routers.donations import router as donations_router
from app.routers.institutions import router as institutions_router
from app.schemas.donation import DonationCreate, DonationRead, DonationUpdate
from app.schemas.institution import InstitutionCreate, InstitutionRead, InstitutionUpdate
from app.seed import seed_demo_data
from app.services.donation_service import create_donation, delete_donation, get_donation, list_donations, update_donation
from app.services.institution_service import create_institution, delete_institution, get_institution, list_institutions, update_institution

settings = get_settings()

app = FastAPI(
    title="Reaproveita - Alimentos",
    version="1.1.0",
    description="API do projeto integrador para gestão de doações alimentares e indicadores operacionais.",
)

origins = [origin.strip() for origin in settings["cors_origins"].split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(donations_router)
app.include_router(institutions_router)
app.include_router(destinations_router)
app.include_router(dashboard_router)


@app.on_event("startup")
def on_startup() -> None:
    database.Base.metadata.create_all(bind=database.engine)
    seed_demo_data()


@app.get("/")
def root():
    return {"message": "Reaproveita - Alimentos API", "docs": "/docs", "status": "ok"}


@app.get("/doacoes", response_model=list[DonationRead], tags=["aliases"])
def list_doacoes_alias(db: Session = Depends(database.get_db)):
    return list_donations(db)


@app.get("/doacoes/{donation_id}", response_model=DonationRead, tags=["aliases"])
def get_donation_alias(donation_id: int, db: Session = Depends(database.get_db)):
    try:
        return get_donation(db, donation_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@app.post("/doacoes", response_model=DonationRead, status_code=status.HTTP_201_CREATED, tags=["aliases"])
def create_donation_alias(payload: DonationCreate, db: Session = Depends(database.get_db)):
    return create_donation(db, payload)


@app.put("/doacoes/{donation_id}", response_model=DonationRead, tags=["aliases"])
def update_donation_alias(donation_id: int, payload: DonationUpdate, db: Session = Depends(database.get_db)):
    try:
        return update_donation(db, donation_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@app.delete("/doacoes/{donation_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["aliases"])
def delete_donation_alias(donation_id: int, db: Session = Depends(database.get_db)):
    try:
        delete_donation(db, donation_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@app.get("/instituicoes", response_model=list[InstitutionRead], tags=["aliases"])
def list_institutions_alias(db: Session = Depends(database.get_db)):
    return list_institutions(db)


@app.get("/instituicoes/{institution_id}", response_model=InstitutionRead, tags=["aliases"])
def get_institution_alias(institution_id: int, db: Session = Depends(database.get_db)):
    try:
        return get_institution(db, institution_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@app.post("/instituicoes", response_model=InstitutionRead, status_code=status.HTTP_201_CREATED, tags=["aliases"])
def create_institution_alias(payload: InstitutionCreate, db: Session = Depends(database.get_db)):
    return create_institution(db, payload)


@app.put("/instituicoes/{institution_id}", response_model=InstitutionRead, tags=["aliases"])
def update_institution_alias(institution_id: int, payload: InstitutionUpdate, db: Session = Depends(database.get_db)):
    try:
        return update_institution(db, institution_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@app.delete("/instituicoes/{institution_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["aliases"])
def delete_institution_alias(institution_id: int, db: Session = Depends(database.get_db)):
    try:
        delete_institution(db, institution_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@app.get("/indicadores", tags=["aliases"])
def get_indicadores_alias(db: Session = Depends(database.get_db)):
    return {
        "total_donations": db.query(Donation).count(),
        "available_donations": db.query(Donation).filter(Donation.status == DonationStatus.DISPONIVEL).count(),
        "handled_donations": db.query(Donation).filter(Donation.status.in_([DonationStatus.DESTINADA, DonationStatus.CONCLUIDA])).count(),
        "total_institutions": db.query(Institution).count(),
    }
