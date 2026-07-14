from database import Base
from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime


class RegistrationModel(Base):
    __tablename__ = 'registrations'

    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('students.id'))
    course_id = Column(Integer, ForeignKey('courses.id'))
    enrolled_at = Column(DateTime, default=datetime.now)
    
    student = relationship(
        "StudentModel",
        back_populates="registrations",
        uselist=False
    )
    
    course = relationship(
        "StudentModel",
        back_populates="registrations",
        uselist=False
    )