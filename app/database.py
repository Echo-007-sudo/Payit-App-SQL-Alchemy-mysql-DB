import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from sqlalchemy.ext.declarative import declarative_base

# Load environment variables from .env file
load_dotenv() 

# --- Retrieve Environment Variables ---
# Note: We must use the service name 'payit_app_db' for internal networking.
# The DB_HOST in your .env is already set correctly to payit_app_db
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST') # e.g., 'payit_app_db'
DB_PORT = os.getenv('DB_PORT', '3306')
DB_DATABASE = os.getenv('DB_DATABASE')

# --- SQLAlchemy URL ---
# Format: mysql+pymysql://user:pass@host:port/database
SQLALCHEMY_DATABASE_URL = (
    f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_DATABASE}'
)

# Create the Engine
# 'echo=True' will print all executed SQL queries to the console (great for debugging)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    echo=True,
    # Use pool_pre_ping to check connection validity before use
    pool_pre_ping=True
)

# Create a base class for declarative class definitions
Base = declarative_base()

# def import_models():
#     import app.models
#     print("SQLAchemy registered successfully")
# import_models()

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Dependency to get the database session (for FastAPI routes)
def get_db():
    """
    Provides a database session and ensures it's closed afterward.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
