from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from core.config import settings

Base = declarative_base()

engine = create_engine(settings.database_url)

SessionLocal = sessionmaker(bind=engine, autoflush= False, autocommit = False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()    