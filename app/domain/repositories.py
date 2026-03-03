from abc import ABC, abstractmethod
from typing import List, Optional, TypeVar, Generic
from app.domain.entities import (
    Equipment, Maintenance, Operator, Assignment, RentalContract, InspectionItem, SparePart
)

T = TypeVar('T')

class BaseRepository(ABC, Generic[T]):
    """Generic base repository defining common CRUD operations."""
    
    @abstractmethod
    def save(self, entity: T) -> T:
        pass

    @abstractmethod
    def get_by_id(self, entity_id: int) -> Optional[T]:
        pass

    @abstractmethod
    def get_all(self) -> List[T]:
        pass
        
    @abstractmethod
    def delete(self, entity_id: int) -> bool:
        pass

# Concrete implementations using the generic in-memory logic
class EquipmentRepository(BaseRepository[Equipment]): pass
class MaintenanceRepository(BaseRepository[Maintenance]): pass
class OperatorRepository(BaseRepository[Operator]): pass
class AssignmentRepository(BaseRepository[Assignment]): pass
class RentalContractRepository(BaseRepository[RentalContract]): pass
class InspectionItemRepository(BaseRepository[InspectionItem]): pass
class SparePartRepository(BaseRepository[SparePart]): pass
