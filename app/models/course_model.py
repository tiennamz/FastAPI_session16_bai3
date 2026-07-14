from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship


class CourseModel(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    max_students = Column(Integer, nullable=False)
    
    registrations = relationship(
        "StudentModel",
        back_populates=True,
        secondary='registrations'
    )