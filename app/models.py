from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    """
    SQLAlchemy Model for the 'farmers' table. 
    (The class is still named User for convenience, but the table name is farmers)
    """
    __tablename__ = "farmers" # <<<--- CHANGE MADE HERE ---<<<

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)
    
    # Required User Fields
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    
    # Security Fields
    hashed_password = Column(String(100), nullable=False) # Stores bcrypt hash
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        """
        String representation for debugging purposes.
        """
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"
