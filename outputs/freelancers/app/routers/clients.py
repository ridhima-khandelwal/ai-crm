from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, deps

router = APIRouter()

@router.post("/", response_model=schemas.Client)
def create_client(client: schemas.ClientCreate, db: Session = Depends(deps.get_db)):
    db_client = models.Client(name=client.name, email=client.email)
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client

@router.get("/", response_model=list[schemas.Client])
def list_clients(db: Session = Depends(deps.get_db), skip: int = 0, limit: int = 10):
    return db.query(models.Client).offset(skip).limit(limit).all()