from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.dashboard import DashboardMetrics
from app.services.dashboard_service import get_dashboard_metrics

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/metrics", response_model=DashboardMetrics)
def read_metrics(db: Session = Depends(get_db)):
    return get_dashboard_metrics(db)


@router.get("/indicadores", response_model=DashboardMetrics)
def read_indicadores(db: Session = Depends(get_db)):
    return get_dashboard_metrics(db)
