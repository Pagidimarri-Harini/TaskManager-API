from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from settings import settings

DATABASE_URL = settings.DATABASE_URL

engine = create_engine(DATABASE_URL)

session = sessionmaker(bind = engine, autoflush = False, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

def get_db():
    db = session()

    try:
        yield db
    finally:
        db.close()
