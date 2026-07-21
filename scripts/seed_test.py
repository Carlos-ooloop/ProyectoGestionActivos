from core.database import SessionLocal
from infrastructure.data.models.user import User
from core.security import hash_password

def seed_test_database():
    db = SessionLocal()
    
    admin = db.query(User).filter(User.email == "admin@test.com").first()
    if not admin:
        admin = User( username = "admin_test",
                     email ="admin@test.com",
                     password = hash_password("1234"),
                     role = "admin")
        db.add(admin)
    customer_user = db.query(User).filter(User.email == "customer@test.com").first()
    if not customer_user:
        customer_user = User( username = "customer_test",
                     email ="customer@test.com",
                     password = hash_password("1234"))
        db.add(customer_user)   
    db.commit()
    db.close()
    if __name__ == "__main__":
        seed_test_database()