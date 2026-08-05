import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import app
from core.database import Base, get_db,engine
from scripts.seed_test import seed_test_database
from scripts.seed_test_assets import seed_assets
Base.metadata.drop_all(bind= engine)
Base.metadata.create_all(bind = engine)
@pytest.fixture(scope="session",autouse=True)
def prepare_test_database():
    seed_test_database()
    seed_assets()

TEST_DATABASE_URL = "postgresql+psycopg://postgres:1234@localhost:5432/asset_db_test"
engine_test = create_engine(TEST_DATABASE_URL)
TestingSessionLocal = sessionmaker(autoflush=False, autocommit = False, bind = engine_test)

def override_get_db():
    db = TestingSessionLocal()
    
    try:
        yield db
    finally:
        db.close() 

app.dependency_overrides[get_db] = override_get_db         