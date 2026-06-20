from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from config import settings
db_url = f"postgresql://{settings.database_username}:{settings.database_pass}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}"
engine = create_engine(db_url)
session = sessionmaker(autoflush=False, autocommit = False, bind= engine)
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()