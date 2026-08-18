from domain.entities.asset import AssetEntity, AssetEntityUpdate
from domain.exceptions.asset import AssetAlreadyActive,AssetAlreadyAssigned,AssetAlreadyExists,AssetInactive,AssetNotAssigned,AssetNotFound,AssetLocationNotFound,AssetModelNotFound,AssetStatusNotFound,AssetTypeNotFound
from infrastructure.repositories.asset_repository import SQLAlchemyAssetRepository
from fastapi import APIRouter,HTTPException,Depends
from presentation.api.routers.auth import admin_required,auth_user
from presentation.api.schemas.asset_schema import AssetCreate,AssetPatch,AssetResponseModel
from infrastructure.data.models.user import User
from core.database import get_db
from sqlalchemy.orm import Session
from application.use_cases.assets_cases import CreateAssetCase,GetAssetCase,PatchAssetCase,ActiveAssetCase,DeleteAssetCase,GetAllAssetsCase,AssignAssetCase,MoveAssetCase,ReturnAssetCase
from application.services.asset_code_generator import AssetCodeGenerator
from presentation.mappers.asset_mapper import asset_create_to_entity,asset_update_to_entity
from domain.exceptions.user import UserNotFound
from infrastructure.repositories.stock_repository import Inventory,InventoryEntity,SQLAlchemyInventoryRepository
from domain.entities.audit_log import AuditLogEntity
from infrastructure.repositories.audit_log_repository import SQLAlchemyAuditLogRepository
from application.use_cases.audit_log_cases import CreateAuditLogCase

router = APIRouter(prefix="/assets", tags=["Assets"])
code = AssetCodeGenerator()



@router.post("/register", response_model= AssetResponseModel,dependencies=[Depends(auth_user)] )
def register_asset(new_asset:AssetCreate, user:User = Depends(auth_user), db:Session = Depends(get_db)):
    inventory_repository = SQLAlchemyInventoryRepository(db)
    repository = SQLAlchemyAssetRepository(db)
    asset_entity = asset_create_to_entity(new_asset)
    create_case = CreateAssetCase(repository=repository,code_generator=code,inventory_repository=inventory_repository)
    try:
     asset = create_case.execute(asset_entity)
    except AssetAlreadyExists:
        raise HTTPException(status_code=400, detail="Asset Already Exists, check serial number")
    except AssetTypeNotFound:
        raise HTTPException(status_code=404, detail="Asset type not found, please check the catalogue of types and verify the id")
    except AssetLocationNotFound:
        raise HTTPException(status_code=404, detail="Asset location not found, please check the catalogue of locations and verify the id")
    except AssetModelNotFound:
        raise HTTPException(status_code=404, detail="Asset model not found, please check the catalogue of models and verify the id")
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="asset",
        action="CREATE",
        entity_id=asset.id,
        user_id=user.id,
        details=f"Asset {asset.asset_code} created: {asset.name}"
    ))

    return asset


@router.patch("/{id}", response_model=AssetResponseModel)
def patch_asset(id:int,patch_asset:AssetPatch, user : User = Depends(admin_required),db:Session = Depends(get_db)):
    patch_entity = asset_update_to_entity(patch_asset)
    repository = SQLAlchemyAssetRepository(db)
    patch_case = PatchAssetCase(repository)
    try:
        asset = patch_case.execute(id, patch_entity)
    
    except AssetNotFound:
        raise HTTPException(status_code=404, detail="Asset doesnt exists, check id")
    except AssetTypeNotFound:
        raise HTTPException(status_code=404, detail="Asset type not found, please check the catalogue of types and verify the id")
    except AssetLocationNotFound:
        raise HTTPException(status_code=404, detail="Asset location not found, please check the catalogue of locations and verify the id")
    except AssetModelNotFound:
        raise HTTPException(status_code=404, detail="Asset model not found, please check the catalogue of models and verify the id")
    except AssetStatusNotFound:
        raise HTTPException(status_code=404, detail="Asset status not found, please check the catalogue of status and verify the id")
    except AssetAlreadyExists:
        raise HTTPException(status_code=400, detail="Asset Already Exists, check serial number")
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="asset",
        action="UPDATE",
        entity_id=asset.id,
        user_id=user.id,
        details=f"Asset {asset.asset_code} updated by {user.username}"
    ))

    return asset    
 
@router.get("/", response_model= list[AssetResponseModel]) 
def get_all(user:User = Depends(auth_user), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyAssetRepository(db)
    get_all_case = GetAllAssetsCase(repository)
    assets = get_all_case.execute()
    return assets 

@router.get("/{id}", response_model= AssetResponseModel) 
def get_asset(id:int,user:User = Depends(auth_user), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyAssetRepository(db)
    get_asset_case = GetAssetCase(repository)
    try:
     assets = get_asset_case.execute(id)
    except AssetNotFound:
        raise HTTPException(status_code=404, detail="Asset not found, check id") 
    return assets 


@router.put("/active/{id}", response_model= AssetResponseModel)
def active_asset(id:int, user:User = Depends(admin_required), db:Session = Depends(get_db)):
    inventory_repository = SQLAlchemyInventoryRepository(db)
    repository = SQLAlchemyAssetRepository(db)
    active_asset_case = ActiveAssetCase(repository,inventory_repository)
    
    try:
        asset = active_asset_case.execute(id)
    except AssetNotFound:      
         raise HTTPException(status_code=404, detail="Asset not found, check id")
    except AssetAlreadyActive:
         raise HTTPException(status_code= 401, detail="This Asset is already active")
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="asset",
        action="ACTIVATE",
        entity_id=asset.id,
        user_id=user.id,
        details=f"Asset {asset.asset_code} activated by {user.username}"
    ))

    return asset  


@router.delete("/{id}", response_model= AssetResponseModel)
def inactive_asset(id:int, user:User = Depends(admin_required), db:Session = Depends(get_db)):
    inventory_repository = SQLAlchemyInventoryRepository(db)
    repository = SQLAlchemyAssetRepository(db)
    delete_asset_case = DeleteAssetCase(repository,inventory_repository)
    
    try:
        asset = delete_asset_case.execute(id)
    except AssetNotFound:      
         raise HTTPException(status_code=404, detail="Asset not found, check id")
    except AssetInactive:
         raise HTTPException(status_code= 401, detail="This Asset is already inactive")
    except ValueError:
         raise HTTPException(status_code=400, detail="Stock not avaible") 
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="asset",
        action="DEACTIVATE",
        entity_id=asset.id,
        user_id=user.id,
        details=f"Asset {asset.asset_code} deactivated by {user.username}"
    ))

    return asset  

@router.patch("/{asset_id}/assign", response_model=AssetResponseModel)
def assign_asset(asset_id:int,user_id:int,user:User = Depends(admin_required),db:Session = Depends(get_db)):
    
    repository = SQLAlchemyAssetRepository(db)
    assign_case = AssignAssetCase(repository)
    
    try:
        asset = assign_case.execute(asset_id=asset_id,user_id=user_id)
    except AssetNotFound:
            raise HTTPException(status_code=404, detail="Asset not found, check asset id")
    except UserNotFound:  
            raise HTTPException(status_code=404, detail="User not found, check user id") 
    except AssetAlreadyAssigned:
            raise HTTPException(status_code=400, detail="This asset is already assigned")
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="asset",
        action="ASSIGN",
        entity_id=asset.id,
        user_id=user.id,
        details=f"Asset {asset.asset_code} assigned to user {user_id} by {user.username}"
    ))

    return asset   



@router.patch("/{asset_id}/return", response_model=AssetResponseModel)
def return_asset(asset_id:int,user:User = Depends(admin_required),db:Session = Depends(get_db)):
    
    repository = SQLAlchemyAssetRepository(db)
    return_case = ReturnAssetCase(repository)
    
    try:
        asset = return_case.execute(asset_id=asset_id)
    except AssetNotFound:
            raise HTTPException(status_code=404, detail="Asset not found, check asset id")
    except AssetNotAssigned:
            raise HTTPException(status_code=400, detail="This asset is not assigned")
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="asset",
        action="RETURN",
        entity_id=asset.id,
        user_id=user.id,
        details=f"Asset {asset.asset_code} returned by {user.username}"
    ))

    return asset    
