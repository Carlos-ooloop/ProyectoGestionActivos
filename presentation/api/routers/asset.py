from domain.entities.asset import AssetEntity, AssetEntityUpdate
from domain.exceptions.asset import AssetAlreadyActive,AssetAlreadyAssigned,AssetAlreadyExists,AssetInactive,AssetNotAssigned,AssetNotFound
from infrastructure.repositories.asset_repository import SQLAlchemyAssetRepository
from fastapi import APIRouter,HTTPException,Depends
from presentation.api.routers.auth import admin_required,auth_user
from presentation.api.schemas.asset_schema import AssetCreate,AssetPatch,AssetResponseModel
from infrastructure.data.models.user import User
from core.database import get_db
from sqlalchemy.orm import Session
from application.use_cases.assets_cases import CreateAssetCase,GetAssetCase,PatchAssetCase,ActiveAssetCase,DeleteAssetCase,GetAllAssetsCase
from application.services.asset_code_generator import AssetCodeGenerator


router = APIRouter(prefix="/assets", tags=["Assets"])
code = AssetCodeGenerator()



@router.post("/register", response_model= AssetResponseModel )
def register_asset(new_asset:AssetCreate, user:User = Depends(auth_user), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyAssetRepository(db)
    create_case = CreateAssetCase(repository,code)
    try:
     asset = create_case.execute(new_asset)
    except AssetAlreadyExists:
        raise HTTPException(status_code=400, detail="Asset Already Exists, check serial number")
    return asset


@router.patch("/{id}", response_model=AssetResponseModel)
def patch_asset(id:int,patch_asset:AssetPatch, user : User = Depends(admin_required),db:Session = Depends(get_db)):
    
    repository = SQLAlchemyAssetRepository(db)
    patch_case = PatchAssetCase(repository)
    try:
        asset = patch_case.execute(id, patch_asset)
    
    except AssetNotFound:
        raise HTTPException(status_code=404, detail="Asset doesnt exists, check id")
    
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