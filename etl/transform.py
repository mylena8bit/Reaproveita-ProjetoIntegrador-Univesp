from __future__ import annotations

import pandas as pd


CATEGORY_MAP = {
    "fruta": "Fruta",
    "frutas": "Fruta",
    "legume": "Legume",
    "legumes": "Legume",
    "verdura": "Verdura",
    "verduras": "Verdura",
    "paes": "Pão",
    "pao": "Pão",
    "pães": "Pão",
    "leite": "Leite",
    "laticinio": "Laticínio",
    "laticinios": "Laticínio",
    "cereais": "Cereal",
    "arroz": "Arroz",
    "feijao": "Feijão",
    "feijoes": "Feijão",
    "carnes": "Carne",
    "ovo": "Ovo",
    "ovos": "Ovo",
    "grãos": "Grão",
    "grãos": "Grão",
}

UNIT_MAP = {
    "kg": "kg",
    "kilograma": "kg",
    "kilogramas": "kg",
    "kilo": "kg",
    "l": "l",
    "lt": "l",
    "litro": "l",
    "litros": "l",
    "un": "un",
    "und": "un",
    "unidade": "un",
    "unidades": "un",
    "pct": "pct",
    "pacote": "pct",
    "pacotes": "pct",
    "cx": "cx",
    "caixa": "cx",
    "caixas": "cx",
    "g": "g",
    "grama": "g",
    "gramas": "g",
}


def _clean_text(series: pd.Series) -> pd.Series:
    return series.fillna("").astype(str).str.strip()


def _normalize_category(value: object) -> str:
    raw = str(value or "").strip().lower()
    if not raw:
        return ""
    return CATEGORY_MAP.get(raw, raw.title())


def _normalize_unit(value: object) -> str:
    raw = str(value or "").strip().lower()
    if not raw:
        return ""
    return UNIT_MAP.get(raw, raw.lower())


def _make_time_dimension(dates: pd.Series) -> pd.DataFrame:
    normalized_dates = pd.to_datetime(dates, errors="coerce").dropna().dt.normalize().drop_duplicates().sort_values()
    if normalized_dates.empty:
        return pd.DataFrame(columns=["time_id", "full_date", "year", "month", "day", "week", "month_name"])

    dim_time = pd.DataFrame({"full_date": normalized_dates.dt.date})
    dim_time = dim_time.drop_duplicates(subset=["full_date"]).reset_index(drop=True)
    dim_time["time_id"] = dim_time.index + 1
    dim_time["year"] = pd.to_datetime(dim_time["full_date"]).dt.year
    dim_time["month"] = pd.to_datetime(dim_time["full_date"]).dt.month
    dim_time["day"] = pd.to_datetime(dim_time["full_date"]).dt.day
    dim_time["week"] = pd.to_datetime(dim_time["full_date"]).dt.isocalendar().week.astype(int)
    dim_time["month_name"] = pd.to_datetime(dim_time["full_date"]).dt.strftime("%B")
    return dim_time[["time_id", "full_date", "year", "month", "day", "week", "month_name"]]


def transform_operational_data(data: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    donations = data["donations"].copy()
    institutions = data["institutions"].copy()
    destinations = data["destinations"].copy()

    if donations.empty:
        donations = pd.DataFrame(columns=["id", "category", "description", "quantity", "unit", "expiration_date", "location", "status", "institution_id", "created_at"])
    else:
        donations = donations.copy()
        donations["category"] = _clean_text(donations["category"]).map(_normalize_category)
        donations["description"] = _clean_text(donations["description"])
        donations["unit"] = _clean_text(donations["unit"]).map(_normalize_unit)
        donations["location"] = _clean_text(donations["location"])
        donations["quantity"] = pd.to_numeric(donations["quantity"], errors="coerce").fillna(0.0)
        donations["expiration_date"] = pd.to_datetime(donations["expiration_date"], errors="coerce")
        donations["created_at"] = pd.to_datetime(donations["created_at"], errors="coerce")
        donations = donations[
            (donations["category"].astype(str).str.len() > 0)
            & (donations["description"].astype(str).str.len() > 0)
            & (donations["location"].astype(str).str.len() > 0)
            & (donations["quantity"] > 0)
            & donations["expiration_date"].notna()
            & (donations["expiration_date"].dt.normalize() >= pd.Timestamp.now().normalize())
        ].copy()
        donations["created_date"] = donations["created_at"].dt.normalize()

    if institutions.empty:
        institutions = pd.DataFrame(columns=["id", "name", "description", "address", "phone", "email", "created_at"])
    else:
        institutions = institutions.copy()
        institutions["name"] = _clean_text(institutions["name"]).str.title()
        institutions["description"] = _clean_text(institutions["description"])
        institutions["address"] = _clean_text(institutions["address"])
        institutions["phone"] = _clean_text(institutions["phone"])
        institutions["email"] = _clean_text(institutions["email"]).str.lower()

    if not donations.empty:
        dim_food = donations[["category", "description"]].drop_duplicates().reset_index(drop=True)
        dim_food["food_id"] = dim_food.index + 1
        dim_food = dim_food[["food_id", "category", "description"]]
    else:
        dim_food = pd.DataFrame(columns=["food_id", "category", "description"])

    if not donations.empty:
        donations = donations.merge(dim_food[["category", "description", "food_id"]], on=["category", "description"], how="left")

    if not institutions.empty:
        dim_institution = institutions[["id", "name", "description", "address", "phone", "email"]].drop_duplicates().reset_index(drop=True)
        dim_institution["institution_key"] = dim_institution.index + 1
        dim_institution = dim_institution[["institution_key", "id", "name", "description", "address", "phone", "email"]].rename(columns={"id": "institution_id"})
    else:
        dim_institution = pd.DataFrame(columns=["institution_key", "institution_id", "name", "description", "address", "phone", "email"])

    if destinations.empty:
        destinations = pd.DataFrame(columns=["id", "donation_id", "institution_id", "quantity_destined", "destination_date", "observation", "created_at"])
    else:
        destinations = destinations.copy()
        destinations["quantity_destined"] = pd.to_numeric(destinations["quantity_destined"], errors="coerce").fillna(0.0)
        destinations["destination_date"] = pd.to_datetime(destinations["destination_date"], errors="coerce")
        destinations["observation"] = _clean_text(destinations["observation"])
        destinations = destinations[
            (destinations["quantity_destined"] > 0)
            & destinations["destination_date"].notna()
            & (destinations["destination_date"].dt.normalize() >= pd.Timestamp.now().normalize())
        ].copy()

    dim_time = _make_time_dimension(pd.concat([
        donations.get("created_at", pd.Series(dtype="datetime64[ns]")),
        destinations.get("destination_date", pd.Series(dtype="datetime64[ns]")),
    ], ignore_index=True))

    if destinations.empty or donations.empty or institutions.empty:
        fact_donations = pd.DataFrame(columns=[
            "fact_id",
            "donation_id",
            "destination_id",
            "food_id",
            "institution_key",
            "time_id",
            "donation_quantity",
            "quantity_destined",
            "donation_status",
            "destination_observation",
            "destination_date",
        ])
    else:
        fact_donations = destinations.merge(
            donations[["id", "quantity", "status", "food_id", "created_date"]],
            left_on="donation_id",
            right_on="id",
            how="inner",
        )
        fact_donations = fact_donations.merge(
            dim_institution[["institution_key", "institution_id"]],
            left_on="institution_id",
            right_on="institution_id",
            how="inner",
        )
        fact_donations["fact_date"] = pd.to_datetime(fact_donations["destination_date"], errors="coerce").dt.normalize()
        fact_donations = fact_donations.merge(dim_time, left_on="fact_date", right_on="full_date", how="left")
        fact_donations["fact_id"] = range(1, len(fact_donations) + 1)
        fact_donations = fact_donations[[
            "fact_id",
            "donation_id",
            "id",
            "food_id",
            "institution_key",
            "time_id",
            "quantity",
            "quantity_destined",
            "status",
            "observation",
            "destination_date",
        ]].rename(columns={
            "id": "destination_id",
            "quantity": "donation_quantity",
            "status": "donation_status",
            "observation": "destination_observation",
        })

    return {
        "dim_alimento": dim_food,
        "dim_instituicao": dim_institution,
        "dim_tempo": dim_time,
        "fato_doacoes": fact_donations,
    }