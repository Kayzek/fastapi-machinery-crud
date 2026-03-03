from fastapi import APIRouter, HTTPException, Depends
from typing import List, Any
import os
from app.presentation import schemas
from app.application.use_cases import CreateUseCase, GetUseCase, GetAllUseCase, UpdateUseCase, DeleteUseCase
from app.infrastructure import repositories as repo_impl
from app.domain import entities
from app.infrastructure.database import SessionLocal, init_db

# Choose between InMemory and Postgres based on DATABASE_URL
DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL:
    # Initialize DB tables if using Postgres
    init_db()
    repos = {
        "equipments": repo_impl.PostgresEquipmentRepository(SessionLocal),
        "maintenances": repo_impl.PostgresMaintenanceRepository(SessionLocal),
        "operators": repo_impl.PostgresOperatorRepository(SessionLocal),
        "assignments": repo_impl.PostgresAssignmentRepository(SessionLocal),
        "rentals": repo_impl.PostgresRentalContractRepository(SessionLocal),
        "inspections": repo_impl.PostgresInspectionItemRepository(SessionLocal),
        "spare_parts": repo_impl.PostgresSparePartRepository(SessionLocal),
    }
else:
    repos = {
        "equipments": repo_impl.InMemoryEquipmentRepository(),
        "maintenances": repo_impl.InMemoryMaintenanceRepository(),
        "operators": repo_impl.InMemoryOperatorRepository(),
        "assignments": repo_impl.InMemoryAssignmentRepository(),
        "rentals": repo_impl.InMemoryRentalContractRepository(),
        "inspections": repo_impl.InMemoryInspectionItemRepository(),
        "spare_parts": repo_impl.InMemorySparePartRepository(),
    }

def get_repo(name: str):
    """Factory to get the right repository as a FastAPI Dependency"""
    def _get_repo():
        return repos[name]
    return _get_repo

def create_router(prefix: str, tag: str, entity_cls, create_schema, response_schema, repo_name: str):
    """Helper function to dynamically generate standard CRUD routes for any entity."""
    router = APIRouter(prefix=prefix, tags=[tag])
    repo_dep = get_repo(repo_name)

    @router.post("/", response_model=response_schema, status_code=201)
    def create(item: create_schema, repo=Depends(repo_dep)): # type: ignore
        use_case = CreateUseCase(repo, entity_cls)
        item_dict = getattr(item, "model_dump", getattr(item, "dict", None))()
        return use_case.execute(**item_dict)

    @router.get("/{item_id}", response_model=response_schema)
    def get(item_id: int, repo=Depends(repo_dep)):
        use_case = GetUseCase(repo)
        result = use_case.execute(item_id)
        if not result:
            raise HTTPException(status_code=404, detail=f"{tag} not found")
        return result

    @router.get("/", response_model=List[response_schema])
    def get_all(repo=Depends(repo_dep)):
        use_case = GetAllUseCase(repo)
        return use_case.execute()

    @router.put("/{item_id}", response_model=response_schema)
    def update(item_id: int, item: create_schema, repo=Depends(repo_dep)): # type: ignore
        use_case = UpdateUseCase(repo, entity_cls)
        item_dict = getattr(item, "model_dump", getattr(item, "dict", None))()
        result = use_case.execute(item_id, **item_dict)
        if not result:
            raise HTTPException(status_code=404, detail=f"{tag} not found")
        return result

    @router.delete("/{item_id}", status_code=204)
    def delete(item_id: int, repo=Depends(repo_dep)):
        use_case = DeleteUseCase(repo)
        if not use_case.execute(item_id):
            raise HTTPException(status_code=404, detail=f"{tag} not found")
        return None
        
    return router

# Automatically create all the routers
router_equipments = create_router("/equipments", "Equipments", entities.Equipment, schemas.EquipmentCreate, schemas.EquipmentResponse, "equipments")
router_maintenances = create_router("/maintenances", "Maintenances", entities.Maintenance, schemas.MaintenanceCreate, schemas.MaintenanceResponse, "maintenances")
router_operators = create_router("/operators", "Operators", entities.Operator, schemas.OperatorCreate, schemas.OperatorResponse, "operators")
router_assignments = create_router("/assignments", "Assignments", entities.Assignment, schemas.AssignmentCreate, schemas.AssignmentResponse, "assignments")
router_rentals = create_router("/rentals", "Rental Contracts", entities.RentalContract, schemas.RentalContractCreate, schemas.RentalContractResponse, "rentals")
router_inspections = create_router("/inspections", "Inspections", entities.InspectionItem, schemas.InspectionItemCreate, schemas.InspectionItemResponse, "inspections")
router_spare_parts = create_router("/spare-parts", "Spare Parts", entities.SparePart, schemas.SparePartCreate, schemas.SparePartResponse, "spare_parts")
