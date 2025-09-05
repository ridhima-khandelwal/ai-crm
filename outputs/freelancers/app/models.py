from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from .database import Base

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    projects = relationship("Project", back_populates="client")

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"))
    client = relationship("Client", back_populates="projects")
    invoices = relationship("Invoice", back_populates="project")

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    project_id = Column(Integer, ForeignKey("projects.id"))
    project = relationship("Project", back_populates="invoices")

class TimeEntry(Base):
    __tablename__ = "timeentries"
    id = Column(Integer, primary_key=True, index=True)
    description = Column(String)
    hours = Column(Float)
    project_id = Column(Integer, ForeignKey("projects.id"))