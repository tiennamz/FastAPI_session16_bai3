from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy import Enum as SQLAlchemyEnum
from enum import Enum
from sqlalchemy.orm import relationship


class StatusStudent(str, Enum):
    ACTIVE = 'ACTIVE'
    INACTIVE = 'INACTIVE'
    

class StudentModel(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    status = Column(SQLAlchemyEnum(StatusStudent), nullable=False, default=StatusStudent.ACTIVE)
    
    registrations = relationship(
        "StudentModel",
        back_populates=True,
        secondary='registrations'
    )

