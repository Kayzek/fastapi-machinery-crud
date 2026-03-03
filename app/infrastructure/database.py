from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import time
from sqlalchemy.exc import OperationalError

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/maquinaria_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class EquipmentModel(Base):
    __tablename__ = "equipments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    brand = Column(String)
    description = Column(String)
    status = Column(String)

class MaintenanceModel(Base):
    __tablename__ = "maintenances"
    id = Column(Integer, primary_key=True, index=True)
    equipment_id = Column(Integer, ForeignKey("equipments.id"))
    description = Column(String)
    cost = Column(Float)

class OperatorModel(Base):
    __tablename__ = "operators"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    license_type = Column(String)

class AssignmentModel(Base):
    __tablename__ = "assignments"
    id = Column(Integer, primary_key=True, index=True)
    equipment_id = Column(Integer, ForeignKey("equipments.id"))
    operator_id = Column(Integer, ForeignKey("operators.id"))
    project_name = Column(String)

class RentalContractModel(Base):
    __tablename__ = "rental_contracts"
    id = Column(Integer, primary_key=True, index=True)
    equipment_id = Column(Integer, ForeignKey("equipments.id"))
    client_name = Column(String)
    cost_per_day = Column(Float)

class InspectionItemModel(Base):
    __tablename__ = "inspections"
    id = Column(Integer, primary_key=True, index=True)
    equipment_id = Column(Integer, ForeignKey("equipments.id"))
    is_safe_to_operate = Column(Boolean)
    notes = Column(String)

class SparePartModel(Base):
    __tablename__ = "spare_parts"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    stock_quantity = Column(Integer)

def init_db():
    retries = 5
    while retries > 0:
        try:
            Base.metadata.create_all(bind=engine)
            print("Successfully connected to the database!")
            break
        except OperationalError:
            retries -= 1
            print(f"Database not ready... retrying in 2s ({retries} retries left)")
            time.sleep(2)
