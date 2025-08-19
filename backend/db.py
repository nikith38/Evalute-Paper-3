from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import MetaData
from sqlalchemy.orm import declarative_base

Base = declarative_base()
metadata_obj = MetaData()

DATABASE_URL="sqlite:///test.db"
engine = create_engine(DATABASE_URL)
SessionLocal=sessionmaker(bind=engine)


