from fastapi import FastAPI
from .database import Base, engine
from .routers import clients, projects, invoices, timeentries

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Freelancers CRM")

app.include_router(clients.router, prefix="/clients", tags=["Clients"])
app.include_router(projects.router, prefix="/projects", tags=["Projects"])
app.include_router(invoices.router, prefix="/invoices", tags=["Invoices"])
app.include_router(timeentries.router, prefix="/timeentries", tags=["TimeEntries"])