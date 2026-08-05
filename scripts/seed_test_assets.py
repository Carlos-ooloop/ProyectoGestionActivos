from core.database import SessionLocal
from infrastructure.data.models.assets.asset import Asset_Location,Asset_Brand,Asset_Model,Asset_Status,Asset_type,Asset

db = SessionLocal()

def seed_asset_types():
    types = ["Laptop", "Desktop","Monitor","Printer","Scanner","Server", "Network Device","Mobile Phone","Tablet","Accessory"]
    
    for name in types:
        exists = db.query(Asset_type).filter(Asset_type.name == name).first()
        if not exists:
            db.add(Asset_type(name = name))
            
            
def seed_asset_brand():
    
    brands = ["Dell","HP","Lenovo","Apple","Asus","Acer","MSI","Samsung","LG","Canon", "Xiaomi", "Midea", "Huawei","Adata","Maxell"]
    
    for name in brands:            
        exists = db.query(Asset_Brand).filter(Asset_Brand.name == name).first()
        if not exists:
            db.add(Asset_Brand(name = name))
            db.commit()
            
            
def seed_asset_models():
    
         dell = db.query(Asset_Brand).filter(Asset_Brand.name == "Dell").first() 
         acer = db.query(Asset_Brand).filter(Asset_Brand.name == "Acer").first() 
         hp = db.query(Asset_Brand).filter(Asset_Brand.name == "HP").first()
         lenovo = db.query(Asset_Brand).filter(Asset_Brand.name == "Lenovo").first() 
         samsung = db.query(Asset_Brand).filter(Asset_Brand.name == "Samsung").first()
         huawei = db.query(Asset_Brand).filter(Asset_Brand.name == "Huawei").first()
         asus = db.query(Asset_Brand).filter(Asset_Brand.name == "Asus").first() 
         msi = db.query(Asset_Brand).filter(Asset_Brand.name == "MSI").first()
         lg = db.query(Asset_Brand).filter(Asset_Brand.name == "LG").first() 
         xiaomi = db.query(Asset_Brand).filter(Asset_Brand.name == "Xiaomi").first()
         midea = db.query(Asset_Brand).filter(Asset_Brand.name == "Midea").first()
         adata = db.query(Asset_Brand).filter(Asset_Brand.name == "Adata").first()
         maxell = db.query(Asset_Brand).filter(Asset_Brand.name == "Maxell").first()
         apple = db.query(Asset_Brand).filter(Asset_Brand.name == "Apple").first()
         canon = db.query(Asset_Brand).filter(Asset_Brand.name == "Canon").first()   
         
         
         models = [Asset_Model(name= "Latitude 5540", brand_id = dell.id),
                   Asset_Model(name= "OptiPlex 7010", brand_id = dell.id),
                   Asset_Model(name= "Elitebook 840", brand_id = hp.id),
                   Asset_Model(name= "ProDesk 400", brand_id = hp.id),
                   Asset_Model(name= "ThinkPad T14", brand_id = lenovo.id),
                   Asset_Model(name= "ThinkCentre M70", brand_id = lenovo.id),
                   Asset_Model(name= "MacBook Pro M4", brand_id = apple.id),
                   Asset_Model(name= "iMac 24", brand_id = apple.id),
                   Asset_Model(name= "ZenBook 14", brand_id = asus.id),
                   Asset_Model(name= "ROG Strix G16", brand_id = asus.id),
                   Asset_Model(name= "Aspire 5", brand_id = acer.id),
                   Asset_Model(name= "Aspire 6", brand_id = acer.id),
                   Asset_Model(name= "MateBook D15", brand_id = huawei.id),
                   Asset_Model(name= "IdeaHub", brand_id = huawei.id),
                   Asset_Model(name= "Galaxy Book4", brand_id = samsung.id),
                   Asset_Model(name= "Smart Monitor M8", brand_id = samsung.id),
                   Asset_Model(name= "Katana 15", brand_id = msi.id),
                   Asset_Model(name= "Prestige 14", brand_id = msi.id),
                   Asset_Model(name= "PIXMA G3110", brand_id = canon.id),
                   Asset_Model(name= "imageRUNNER 2425", brand_id = canon.id),
                   Asset_Model(name= "DualUp 28MQ780", brand_id = lg.id),
                   Asset_Model(name= "Gram 16", brand_id = lg.id),
                   Asset_Model(name= "Mission II", brand_id = midea.id),
                   Asset_Model(name= "Inverter Xtreme", brand_id = midea.id),
                   Asset_Model(name= "RedmiBook 15", brand_id = xiaomi.id),
                   Asset_Model(name= "Pad 6", brand_id = xiaomi.id),
                   Asset_Model(name= "USB Flash 64GB", brand_id = maxell.id),
                   Asset_Model(name= "External HDD 1TB", brand_id = maxell.id),
                   Asset_Model(name= "HV620S 1TB", brand_id = adata.id),
                   Asset_Model(name= "SU650 SSD", brand_id = adata.id)]
        
         db.add_all(models)
         
         
def seed_asset_status():
    status = ["active", "inactive", "assigned","maintenance"]
    for name in status:
        exists = db.query(Asset_Status).filter(Asset_Status.name == name).first()
        if not exists:
            db.add(Asset_Status(name = name))
                     
                     
def seed_asset_location():
    locations = [Asset_Location(name = "Head Office"),
                 Asset_Location(name = "Reception"),
                 Asset_Location(name = "IT Department"),
                 Asset_Location(name = "Software Development"),
                 Asset_Location(name = "Technical Support"),
                 Asset_Location(name = "Server Room"),
                 Asset_Location(name = "Human Resources"),
                 Asset_Location(name = "Finance"),
                 Asset_Location(name = "Accounting"),
                 Asset_Location(name = "Sales"),
                 Asset_Location(name = "Marketing"),
                 Asset_Location(name = "Operations"),
                 Asset_Location(name = "Warehouse"),
                 Asset_Location(name = "Storage Room"),
                 Asset_Location(name = "Conference Room A"),
                 Asset_Location(name = "Conference Room B"),
                 Asset_Location(name = "Executive Office")] 
    db.add_all(locations)
    
     
def seed_assets():
        
        seed_asset_brand()   
        seed_asset_location()                
        seed_asset_types()
        seed_asset_models()
        seed_asset_status()
        
        db.commit()
        db.close()
        
        print ("Asset catalog seeded successfully")
        
if __name__ == "__main__":
        seed_assets()    