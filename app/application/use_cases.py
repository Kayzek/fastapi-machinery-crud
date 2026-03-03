from typing import List, Optional, TypeVar, Generic
from app.domain.repositories import BaseRepository

T = TypeVar('T')

class CreateUseCase(Generic[T]):
    """Generic Use Case for creating an entity."""
    def __init__(self, repository: BaseRepository[T], entity_class: type[T]):
        self.repository = repository
        self.entity_class = entity_class

    def execute(self, **kwargs) -> T:
        entity = self.entity_class(id=None, **kwargs)
        return self.repository.save(entity)

class GetUseCase(Generic[T]):
    """Generic Use Case for fetching an entity by ID."""
    def __init__(self, repository: BaseRepository[T]):
        self.repository = repository

    def execute(self, entity_id: int) -> Optional[T]:
        return self.repository.get_by_id(entity_id)

class GetAllUseCase(Generic[T]):
    """Generic Use Case for fetching all entities."""
    def __init__(self, repository: BaseRepository[T]):
        self.repository = repository

    def execute(self) -> List[T]:
        return self.repository.get_all()

class UpdateUseCase(Generic[T]):
    """Generic Use Case for updating an existing entity."""
    def __init__(self, repository: BaseRepository[T], entity_class: type[T]):
        self.repository = repository
        self.entity_class = entity_class

    def execute(self, entity_id: int, **kwargs) -> Optional[T]:
        existing = self.repository.get_by_id(entity_id)
        if not existing:
            return None
        entity = self.entity_class(id=entity_id, **kwargs)
        return self.repository.save(entity)

class DeleteUseCase(Generic[T]):
    """Generic Use Case for deleting an entity."""
    def __init__(self, repository: BaseRepository[T]):
        self.repository = repository

    def execute(self, entity_id: int) -> bool:
        return self.repository.delete(entity_id)
