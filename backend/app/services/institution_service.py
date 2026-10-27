from sqlalchemy.orm import Session

from app.models.institution import Institution


def list_institutions(db: Session):
    return db.query(Institution).order_by(Institution.created_at.desc()).all()


def get_institution(db: Session, institution_id: int) -> Institution:
    institution = db.get(Institution, institution_id)
    if not institution:
        raise ValueError("Instituição não encontrada")
    return institution


def create_institution(db: Session, payload):
    institution = Institution(**payload.model_dump())
    db.add(institution)
    db.commit()
    db.refresh(institution)
    return institution


def update_institution(db: Session, institution_id: int, payload):
    institution = get_institution(db, institution_id)
    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(institution, key, value)
    db.commit()
    db.refresh(institution)
    return institution


def delete_institution(db: Session, institution_id: int):
    institution = get_institution(db, institution_id)
    db.delete(institution)
    db.commit()


def count_institutions(db: Session) -> int:
    return db.query(Institution).count()
