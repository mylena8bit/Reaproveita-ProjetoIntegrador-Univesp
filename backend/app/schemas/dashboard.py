from pydantic import BaseModel


class DashboardMetrics(BaseModel):
    total_donations: int
    available_donations: int
    handled_donations: int
    total_institutions: int
    total_food_quantity_donated: float
