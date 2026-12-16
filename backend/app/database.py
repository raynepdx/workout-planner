#first stab at setting up the connection between python and postgres database. This file will be used to create the database connection and session for the application
#every other file will import this file to get access to the database connection and session
import os #used to get environment variables from .env file
from dotenv import load_dotenv # used to load environment variables from .env file

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv() #load environment variables from .env file

#create_engine builds the object that manages connections to the database
#sessionmaker builds sessions (duh)
#declarativebase is the parent for all table clases that will inherit from it. It is used to create the tables in the database

#hard coding the password into the url for now. will change this later to use environment variables for security reasons

DATABASE_URL = os.environ["DATABASE_URL"]

#engine will manage a pool of open connections and reuse them. Faster than connecting from scratch every time.

engine = create_engine(DATABASE_URL)

#sessionlocal is the factory for creating new sessions with each call.
#to clarify for myself, session = workspace for each unit of work.
#read, add, change, etc. objects in it. When done, commit the changes and close the session.

SessionLocal = sessionmaker(bind=engine)

#INTENTIONALY LEFT BLANK. This is the base class for all table classes that will inherit from it. It is used to create the tables in the database.
class Base(DeclarativeBase): 
    pass

#open session and close it afterward. FASTAPI will call this for each request -> need to hook up with Depends() first
def get_database():
    database = SessionLocal() #new session
    try:
        yield database #hands out the session to the caller. The caller will use it to interact with the database.
    finally:
        database.close()