from pydantic import BaseModel, ConfigDict

# Shared configuration for response models
response_config = ConfigDict(from_attributes=True)

# Equipment
class EquipmentBase(BaseModel): name: str; brand: str; description: str; status: str
class EquipmentCreate(EquipmentBase): pass
class EquipmentResponse(EquipmentBase): 
    id: int
    model_config = response_config

# Maintenance
class MaintenanceBase(BaseModel): equipment_id: int; description: str; cost: float
class MaintenanceCreate(MaintenanceBase): pass
class MaintenanceResponse(MaintenanceBase): 
    id: int
    model_config = response_config

# Operator
class OperatorBase(BaseModel): name: str; license_type: str
class OperatorCreate(OperatorBase): pass
class OperatorResponse(OperatorBase): 
    id: int
    model_config = response_config

# Assignment
class AssignmentBase(BaseModel): equipment_id: int; operator_id: int; project_name: str
class AssignmentCreate(AssignmentBase): pass
class AssignmentResponse(AssignmentBase): 
    id: int
    model_config = response_config

# Rental Contract
class RentalContractBase(BaseModel): equipment_id: int; client_name: str; cost_per_day: float
class RentalContractCreate(RentalContractBase): pass
class RentalContractResponse(RentalContractBase): 
    id: int
    model_config = response_config

# Inspection Item
class InspectionItemBase(BaseModel): equipment_id: int; is_safe_to_operate: bool; notes: str
class InspectionItemCreate(InspectionItemBase): pass
class InspectionItemResponse(InspectionItemBase): 
    id: int
    model_config = response_config

# Spare Part
class SparePartBase(BaseModel): name: str; stock_quantity: int
class SparePartCreate(SparePartBase): pass
class SparePartResponse(SparePartBase): 
    id: int
    model_config = response_config
