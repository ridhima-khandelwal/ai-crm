from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, deps

router = APIRouter()

@router.post("/", response_model=schemas.TimeEntry)
def create_time_entry(timeentry: schemas.TimeEntryCreate, db: Session = Depends(deps.get_db)):
    db_entry = models.TimeEntry(description=timeentry.description, hours=timeentry.hours, project_id=timeentry.project_id)
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry

@router.get("/", response_model=list[schemas.TimeEntry])
def list_time_entries(db: Session = Depends(deps.get_db), skip: int = 0, limit: int = 10):
    return db.query(models.TimeEntry).offset(skip).limit(limit).all()