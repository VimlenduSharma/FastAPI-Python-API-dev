from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings
import psycopg

#SQLALCHEMY_DATABASE_URL = 'postgresql://<username>:<password>@<ip-address/hostname>/<database-name>'

SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}/{settings.database_name}'

#engine is responsible for establishing the connection

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionaLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)

Base = declarative_base()

#dependency 
def get_db(): #we keep this calling this fn. every time we get a request to any of our API endpt.
    db = SessionaLocal()
    try:
        yield db
    finally:
        db.close()