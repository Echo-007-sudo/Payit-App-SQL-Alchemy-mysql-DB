from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text
from . import models, schema, utils
from .database import engine, get_db, Base
from .models import User
from . import models
# from .schema import UserCreate, UserResponse
# from .utils import hashed_password_bytes 



# --- 1. Create Tables ---
# This command looks at the models defined using 'Base' and creates the
# corresponding tables in the MySQL database if they don't already exist.
Base.metadata.create_all(bind=engine)

# --- 2. Initialize FastAPI App ---
app = FastAPI(
    title="PayIT",
    description="Exchange-Point for Farmers and Buyers .",
    version="0.0.1"
)

# --- 3. Health Check Route ---
@app.get("/health", tags=["System"])
def health_check(db: Session = Depends(get_db)):
    """
    Checks the status of the API and the Database connection.
    """
    try:
        # Execute a simple query to confirm database connectivity
        db.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        # If the query fails, return an internal server error status
        print(f"Database connection error: {e}")
        raise HTTPException(
            status_code=503, 
            detail="Database service unavailable"
        )
    
@app.get("/", status_code=status.HTTP_200_OK)
def welcome():
    return {"message": "Welcome to PayIT "}

@app.post(
    "/farmers/", # Using /farmers/ endpoint to match the table name
    response_model=schema.UserResponse, 
    status_code=status.HTTP_201_CREATED,
    tags=["Farmers"]
)
def create_user(user: schema.UserCreate, db: Session = Depends(get_db)):
    """
    Creates a new farmer account (user), storing the plain password temporarily.
    """
    try:
        # Check if the user already exists (by email or username)
        existing_user = db.query(models.User).filter(
            (models.User.email == user.email) | (models.User.username == user.username)
        ).first()
        
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username or email already registered."
            )

        # 1. Use the temporary utility function
        password_to_store = utils.get_password_placeholder(user.password)

        # 2. Create the SQLAlchemy model instance
        db_user = models.User(
            username=user.username,
            email=user.email,
            # Pass the placeholder value to the required column
            hashed_password=password_to_store 
        )

        # 3. Add to session, commit, and refresh
        db.add(db_user)
        db.commit()
        db.refresh(db_user)

        # 4. Return the created user object
        return db_user

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        print(f"Error creating user: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error during user creation."
        )