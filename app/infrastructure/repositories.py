from typing import List, Optional, TypeVar, Dict, Generic, Type
from app.domain.repositories import BaseRepository
from app.domain.entities import (
    Equipment, Maintenance, Operator, Assignment, RentalContract, InspectionItem, SparePart
)
from sqlalchemy.orm import Session
from app.infrastructure.database import (
    EquipmentModel, MaintenanceModel, OperatorModel, AssignmentModel,
    RentalContractModel, InspectionItemModel, SparePartModel
)

T = TypeVar('T')
M = TypeVar('M')

class InMemoryBaseRepository(Generic[T]):
    """Generic InMemory Repository for fast testing."""
    def __init__(self):
        self.entities: Dict[int, T] = {}
        self.current_id = 1

    def save(self, entity: T) -> T:
        if getattr(entity, 'id', None) is None:
            setattr(entity, 'id', self.current_id)
            self.current_id += 1
        self.entities[entity.id] = entity
        return entity

    def get_by_id(self, entity_id: int) -> Optional[T]:
        return self.entities.get(entity_id)

    def get_all(self) -> List[T]:
        return list(self.entities.values())
        
    def delete(self, entity_id: int) -> bool:
        if entity_id in self.entities:
            del self.entities[entity_id]
            return True
        return False

class PostgresBaseRepository(Generic[T, M]):
    """Generic Postgres Repository using SQLAlchemy."""
    def __init__(self, session_factory, model: Type[M], entity_class: Type[T]):
        self.session_factory = session_factory
        self.model = model
        self.entity_class = entity_class

    def _to_entity(self, model_instance: M) -> T:
        data = {c.name: getattr(model_instance, c.name) for c in model_instance.__table__.columns}
        return self.entity_class(**data)

    def save(self, entity: T) -> T:
        with self.session_factory() as session:
            data = {k: v for k, v in entity.__dict__.items() if k != 'id' or v is not None}
            if entity.id:
                db_item = session.query(self.model).filter(getattr(self.model, 'id') == entity.id).first()
                for key, value in data.items():
                    setattr(db_item, key, value)
            else:
                db_item = self.model(**data)
                session.add(db_item)
            session.commit()
            session.refresh(db_item)
            return self._to_entity(db_item)

    def get_by_id(self, entity_id: int) -> Optional[T]:
        with self.session_factory() as session:
            db_item = session.query(self.model).filter(getattr(self.model, 'id') == entity_id).first()
            return self._to_entity(db_item) if db_item else None

    def get_all(self) -> List[T]:
        with self.session_factory() as session:
            items = session.query(self.model).all()
            return [self._to_entity(item) for item in items]
        
    def delete(self, entity_id: int) -> bool:
        with self.session_factory() as session:
            db_item = session.query(self.model).filter(getattr(self.model, 'id') == entity_id).first()
            if db_item:
                session.delete(db_item)
                session.commit()
                return True
            return False

# Concrete implementations
class InMemoryEquipmentRepository(InMemoryBaseRepository[Equipment]): pass
class InMemoryMaintenanceRepository(InMemoryBaseRepository[Maintenance]): pass
class InMemoryOperatorRepository(InMemoryBaseRepository[Operator]): pass
class InMemoryAssignmentRepository(InMemoryBaseRepository[Assignment]): pass
class InMemoryRentalContractRepository(InMemoryBaseRepository[RentalContract]): pass
class InMemoryInspectionItemRepository(InMemoryBaseRepository[InspectionItem]): pass
class InMemorySparePartRepository(InMemoryBaseRepository[SparePart]): pass

class PostgresEquipmentRepository(PostgresBaseRepository[Equipment, EquipmentModel]):
    def __init__(self, session_factory):
        super().__init__(session_factory, EquipmentModel, Equipment)

class PostgresMaintenanceRepository(PostgresBaseRepository[Maintenance, MaintenanceModel]):
    def __init__(self, session_factory):
        super().__init__(session_factory, MaintenanceModel, Maintenance)

class PostgresOperatorRepository(PostgresBaseRepository[Operator, OperatorModel]):
    def __init__(self, session_factory):
        super().__init__(session_factory, OperatorModel, Operator)

class PostgresAssignmentRepository(PostgresBaseRepository[Assignment, AssignmentModel]):
    def __init__(self, session_factory):
        super().__init__(session_factory, AssignmentModel, Assignment)

class PostgresRentalContractRepository(PostgresBaseRepository[RentalContract, RentalContractModel]):
    def __init__(self, session_factory):
        super().__init__(session_factory, RentalContractModel, RentalContract)

class PostgresInspectionItemRepository(PostgresBaseRepository[InspectionItem, InspectionItemModel]):
    def __init__(self, session_factory):
        super().__init__(session_factory, InspectionItemModel, InspectionItem)

class PostgresSparePartRepository(PostgresBaseRepository[SparePart, SparePartModel]):
    def __init__(self, session_factory):
        super().__init__(session_factory, SparePartModel, SparePart)
