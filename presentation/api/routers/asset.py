from domain.entities.asset import AssetEntity, AssetEntityUpdate
from domain.exceptions.asset import AssetAlreadyActive,AssetAlreadyAssigned,AssetAlreadyExists,AssetInactive,AssetNotAssigned,AssetNotFound,AssetLocationNotFound,AssetModelNotFound,AssetStatusNotFound,AssetTypeNotFound
from infrastructure.repositories.asset_repository import SQLAlchemyAssetRepository
from fastapi import APIRouter,HTTPException,Depends
from presentation.api.routers.auth import admin_required,auth_user
from presentation.api.schemas.asset_schema import AssetCreate,AssetPatch,AssetResponseModel
from infrastructure.data.models.user import User
from core.database import get_db
from sqlalchemy.orm import Session
from application.use_cases.assets_cases import CreateAssetCase,GetAssetCase,PatchAssetCase,ActiveAssetCase,DeleteAssetCase,GetAllAssetsCase
from application.services.asset_code_generator import AssetCodeGenerator
from presentation.mappers.asset_mapper import asset_create_to_entity,asset_update_to_entity

router = APIRouter(prefix="/assets", tags=["Assets"])
code = AssetCodeGenerator()



@router.post("/register", response_model= AssetResponseModel,dependencies=[Depends(auth_user)] )
def register_asset(new_asset:AssetCreate, user:User = Depends(auth_user), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyAssetRepository(db)
    asset_entity = asset_create_to_entity(new_asset)
    create_case = CreateAssetCase(repository,code)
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
    
    repository = SQLAlchemyAssetRepository(db)
    active_asset_case = ActiveAssetCase(repository)
    
    try:
        asset = active_asset_case.execute(id)
    except AssetNotFound:      
         raise HTTPException(status_code=404, detail="Asset not found, check id")
    except AssetAlreadyActive:
         raise HTTPException(status_code= 401, detail="This Asset is already active")
     
    return asset  


@router.delete("/{id}", response_model= AssetResponseModel)
def inactive_asset(id:int, user:User = Depends(admin_required), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyAssetRepository(db)
    delete_asset_case = DeleteAssetCase(repository)
    
    try:
        asset = delete_asset_case.execute(id)
    except AssetNotFound:      
         raise HTTPException(status_code=404, detail="Asset not found, check id")
    except AssetInactive:
         raise HTTPException(status_code= 401, detail="This Asset is already inactive")
     
    return asset  