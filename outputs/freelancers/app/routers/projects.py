from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, deps

router = APIRouter()

@router.post("/", response_model=schemas.Project)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(deps.get_db)):
    db_project = models.Project(name=project.name, client_id=project.client_id)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

@router.get("/", response_model=list[schemas.Project])
def list_projects(db: Session = Depends(deps.get_db), skip: int = 0, limit: int = 10):
    return db.query(models.Project).offset(skip).limit(limit).all()