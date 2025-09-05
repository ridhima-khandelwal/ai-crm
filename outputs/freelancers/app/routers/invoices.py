from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, deps

router = APIRouter()

@router.post("/", response_model=schemas.Invoice)
def create_invoice(invoice: schemas.InvoiceCreate, db: Session = Depends(deps.get_db)):
    db_invoice = models.Invoice(amount=invoice.amount, project_id=invoice.project_id)
    db.add(db_invoice)
    db.commit()
    db.refresh(db_invoice)
    return db_invoice

@router.get("/", response_model=list[schemas.Invoice])
def list_invoices(db: Session = Depends(deps.get_db), skip: int = 0, limit: int = 10):
    return db.query(models.Invoice).offset(skip).limit(limit).all()