from domain.entities.asset import AssetEntity, AssetEntityUpdate
from domain.exceptions.asset import AssetAlreadyActive,AssetAlreadyAssigned,AssetAlreadyExists,AssetInactive,AssetLocationNotFound,AssetModelNotFound,AssetNotAssigned,AssetNotAssigned,AssetNotFound,AssetStatusNotFound,AssetTypeNotFound
from tests.application.fakes.fake_asset_repository import FakeAssetRepository
from application.use_cases.assets_cases import CreateAssetCase,ActiveAssetCase,DeleteAssetCase,GetAssetCase,PatchAssetCase,GetAllAssetsCase, AssignAssetCase,MoveAssetCase,ReturnAssetCase
import pytest
from application.services.asset_code_generator import AssetCodeGenerator
from domain.exceptions.user import UserNotFound
from tests.application.fakes.fake_stock_repository import FakeInventoryRepository


def test_create_asset_case_success():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-1", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   inventory_repository = FakeInventoryRepository()
   repository = FakeAssetRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   
   assert asset.name == "SixPack"
   assert asset.serial_number == "LAP-1"
   assert len(repository.assets) == 1 
   
   
def test_create_asset_case_unsuccessfully_by_serial_number():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-2", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   inventory_repository = FakeInventoryRepository()
   repository = FakeAssetRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   with pytest.raises(AssetAlreadyExists):
    asset = create_case.execute(new_asset)
    
    
def test_create_asset_case_unsuccessfully_by_type_not_found():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-3", model_id=5,location=14, asset_type = 71,assigned_to = 1,purchase_price = 299.99)
   inventory_repository = FakeInventoryRepository()
   repository = FakeAssetRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   with pytest.raises(AssetTypeNotFound):
    asset = create_case.execute(new_asset)  
    
    
    
def test_create_asset_case_unsuccessfully_by_location_not_found():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-4", model_id=5,location=40, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   inventory_repository = FakeInventoryRepository()
   repository = FakeAssetRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   with pytest.raises(AssetLocationNotFound):
    asset = create_case.execute(new_asset)      
   
   
def test_create_asset_case_unsuccessfully_by_model_not_found():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-5", model_id=100,location=4, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   inventory_repository = FakeInventoryRepository()
   repository = FakeAssetRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   with pytest.raises(AssetModelNotFound):
    asset = create_case.execute(new_asset)     
   
def test_patch_asset_case_success():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-6", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = PatchAssetCase(repository)
   
   patch_new_asset = AssetEntityUpdate(name="SixPack", description="Number2", serial_number="LAP-66", model_id=6,location=14, asset_type = 1,assigned_to = 1,purchase_price = 29.99)
   
   patch_asset = patch_case.execute(id=asset_id,asset_act=patch_new_asset)
   
   assert patch_asset.description == "Number2"
   assert patch_asset.serial_number == "LAP-66"
   
def test_patch_asset_case_unsuccessfully_by_id():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-8", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   inventory_repository = FakeInventoryRepository()
   repository = FakeAssetRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = PatchAssetCase(repository)
   
   patch_new_asset = AssetEntityUpdate(name="SixPack", description="Number2", serial_number="LAP-66978956", model_id=6,location=14, asset_type = 1,assigned_to = 1,purchase_price = 29.99)
   
   with pytest.raises(AssetNotFound):
    patch_case.execute(id=99,asset_act=patch_new_asset)   
    
    
    
def test_patch_asset_case_unsuccessfully_by_location():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-9", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   
   inventory_repository = FakeInventoryRepository()
   
   repository = FakeAssetRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = PatchAssetCase(repository)
   
   patch_new_asset = AssetEntityUpdate(name="SixPack", description="Number2", serial_number="LAP-6566", model_id=6,location=92, asset_type = 1,assigned_to = 1,purchase_price = 29.99)
   
   with pytest.raises(AssetLocationNotFound):
    patch_case.execute(id=asset_id,asset_act=patch_new_asset)     
    
    
def test_patch_asset_case_unsuccessfully_by_asset_type():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-10", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = PatchAssetCase(repository)
   
   patch_new_asset = AssetEntityUpdate(name="SixPack", description="Number2", serial_number="LAP-64312", model_id=6,location=9, asset_type = 100,assigned_to = 1,purchase_price = 29.99)
   
   with pytest.raises(AssetTypeNotFound):
    patch_case.execute(id=asset_id,asset_act=patch_new_asset)
    
    
    
def test_patch_asset_case_unsuccessfully_by_model():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-11", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = PatchAssetCase(repository)
   
   patch_new_asset = AssetEntityUpdate(name="SixPack", description="Number2", serial_number="LAP-65654", model_id=66,location=9, asset_type = 1,assigned_to = 1,purchase_price = 29.99)
   
   with pytest.raises(AssetModelNotFound):
    patch_case.execute(id=asset_id,asset_act=patch_new_asset)              
    
    
def test_patch_asset_case_unsuccessfully_by_status():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-12", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = PatchAssetCase(repository)
   
   patch_new_asset = AssetEntityUpdate(name="SixPack", description="Number2", serial_number="LAP-65/", model_id=66,location=9, asset_type = 1,assigned_to = 1,purchase_price = 29.99,status=100)
   
   with pytest.raises(AssetStatusNotFound):
    patch_case.execute(id=asset_id,asset_act=patch_new_asset)      
    
    
def test_delete_asset_case_success():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-13", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = DeleteAssetCase(repository,inventory_repository=inventory_repository)
   
   patch_asset = patch_case.execute(id=asset_id)
   
   assert patch_asset.status == 2    
   
   
def test_delete_asset_case_unsuccessfully_by_id():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-14", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = DeleteAssetCase(repository,inventory_repository=inventory_repository)
   
   with pytest.raises(AssetNotFound):
    patch_asset = patch_case.execute(id=100)
    
    
def test_delete_asset_case_unsuccessfully_by_inactive():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-15", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99,status = 2)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = DeleteAssetCase(repository,inventory_repository=inventory_repository)
   
   with pytest.raises(AssetInactive):
    patch_asset = patch_case.execute(id=asset_id)   
    
    
    
def test_activate_asset_case_success():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-16", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99,status = 2)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = ActiveAssetCase(repository,inventory_repository=inventory_repository)
   
   patch_asset = patch_case.execute(id=asset_id)
   
   
   assert patch_asset.status == 1  
   
   
   
def test_activate_asset_case_unsuccessfully_by_id():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-17", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99,status = 2)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = ActiveAssetCase(repository,inventory_repository=inventory_repository)
   with pytest.raises(AssetNotFound):
    patch_asset = patch_case.execute(id=100)
   
   
def test_activate_asset_case_unsuccessfully_by_activate():
   
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-17", model_id=5,location=14, asset_type = 1,assigned_to = 1,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository()
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   
   patch_case = ActiveAssetCase(repository,inventory_repository=inventory_repository)
   with pytest.raises(AssetAlreadyActive):
    patch_asset = patch_case.execute(asset_id)
    
    
def test_assign_asset_case_successfully():
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-18", model_id=5,location=14, asset_type = 1,assigned_to = None,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository() 
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   change_location = AssignAssetCase(repository)
   asset = change_location.execute(asset_id=asset_id,user_id=2)
   
   assert asset.assigned_to == 2
   
   
def test_assign_asset_case_unsuccessfully_by_asset_not_found():
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-19", model_id=5,location=14, asset_type = 1,assigned_to = None,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository() 
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   change_location = AssignAssetCase(repository)
   with pytest.raises(AssetNotFound):
     asset = change_location.execute(asset_id=100,user_id=2)
     
     
     
def test_assign_asset_case_unsuccessfully_by_user_not_found():
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-20", model_id=5,location=14, asset_type = 1,assigned_to = None,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository() 
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   change_location = AssignAssetCase(repository)
   with pytest.raises(UserNotFound):
     asset = change_location.execute(asset_id=asset_id,user_id=10)     
     
def test_assign_asset_case_unsuccessfully_by_asset_already_assigned():
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-21", model_id=5,location=14, asset_type = 1,assigned_to = 2,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository() 
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   change_location = AssignAssetCase(repository)
   with pytest.raises(AssetAlreadyAssigned):
     asset = change_location.execute(asset_id=asset_id,user_id=1)         
      
def test_assign_return_case_successfully():
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-22", model_id=5,location=14, asset_type = 1,assigned_to = None,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository() 
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   change_location = AssignAssetCase(repository)
   asset = change_location.execute(asset_id=asset_id,user_id=2)
   
   return_asset = ReturnAssetCase(repository)
   
   asset = return_asset.execute(asset_id)
   
   assert asset.assigned_to == None
   
   
   
def test_assign_return_case_unsuccessfully_by_asset_not_found():
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-22", model_id=5,location=14, asset_type = 1,assigned_to = None,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository() 
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   change_location = AssignAssetCase(repository)
   asset = change_location.execute(asset_id=asset_id,user_id=2)
   
   return_asset = ReturnAssetCase(repository)
   with pytest.raises(AssetNotFound):
    return_asset.execute(100)
    
    
    
def test_assign_return_case_unsuccessfully_by_asset_not_assigned():
   
   code = AssetCodeGenerator()
   new_asset = AssetEntity(name="SixPack", description="Number1", serial_number="LAP-22", model_id=5,location=14, asset_type = 1,assigned_to = None,purchase_price = 299.99,status = 1)
   repository = FakeAssetRepository()
   inventory_repository = FakeInventoryRepository() 
   create_case = CreateAssetCase(repository = repository, code_generator=code,inventory_repository=inventory_repository)
   
   asset = create_case.execute(new_asset)
   
   asset_id = asset.id
   change_location = AssignAssetCase(repository)
   asset = change_location.execute(asset_id=asset_id,user_id=2)
   
   return_asset = ReturnAssetCase(repository)
   return_asset.execute(asset_id)
   with pytest.raises(AssetNotAssigned):
     return_asset.execute(asset_id)  
   
  
      
   