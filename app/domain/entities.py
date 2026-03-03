from dataclasses import dataclass
from typing import Optional

@dataclass
class Equipment:
    id: Optional[int]
    name: str
    brand: str
    description: str
    status: str

@dataclass
class Maintenance:
    id: Optional[int]
    equipment_id: int
    description: str
    cost: float

@dataclass
class Operator:
    id: Optional[int]
    name: str
    license_type: str

@dataclass
class Assignment:
    id: Optional[int]
    equipment_id: int
    operator_id: int
    project_name: str

@dataclass
class RentalContract:
    id: Optional[int]
    equipment_id: int
    client_name: str
    cost_per_day: float

@dataclass
class InspectionItem:
    id: Optional[int]
    equipment_id: int
    is_safe_to_operate: bool
    notes: str

@dataclass
class SparePart:
    id: Optional[int]
    name: str
    stock_quantity: int
