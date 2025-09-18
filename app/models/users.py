import enum
from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    Text,
    String,
    DateTime,
    CheckConstraint,
    Enum
)

from ..database import Base


class UserTypes(str,enum.Enum):
    ADMIN = "admin"
    ORGANIZER = "organizer"
    USER = "user"

class Genre:
    drama = "drama"
    fantastic = "fantastika"
    
    
class Users(Base):
    __tablename__ = "users"
    
    id = Column("id",Integer, primary_key=True, index = True)
    username = Column("username", String(length=50), unique=True, nullable=False)
    email = Column(String(100) ,unique=True ,nullable=False)
    
    full_name = Column(String(100), nullable=False)
    hashed_password = Column(Text, nullable=False)
    user_type = Column(Enum(UserTypes), default=UserTypes.USER, nullable=False)
    
    created_at = Column("created_at",DateTime,default=datetime.utcnow)
    updated_at = Column("updated_at",DateTime,onupdate=datetime.utcnow)
    
    __table_args__ = (
        CheckConstraint("char_length(username) >= 3",name="username_min_length"),
        CheckConstraint("char_length(full_name) >= 3",name="full_name_min_length")
    )