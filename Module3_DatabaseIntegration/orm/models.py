import os
from sqlalchemy import create_engine, Column, Integer, String, Date, Numeric, ForeignKey, CheckConstraint
from sqlalchemy.orm import declarative_base, relationship

# Database connection URL for PostgreSQL using the current user over Unix socket
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2:///college_db_orm")

# Create engine
engine = create_engine(DATABASE_URL, echo=False)

# Declarative base class
Base = declarative_base()

class Department(Base):
    __tablename__ = "departments"
    
    department_id = Column(Integer, primary_key=True, autoincrement=True)
    dept_name = Column(String(100), nullable=False)
    head_of_dept = Column(String(100), nullable=False)
    budget = Column(Numeric(12, 2), nullable=False)
    
    # Relationships
    students = relationship("Student", back_populates="department", cascade="all, delete-orphan")
    courses = relationship("Course", back_populates="department", cascade="all, delete-orphan")
    professors = relationship("Professor", back_populates="department", cascade="all, delete-orphan")

class Student(Base):
    __tablename__ = "students"
    
    student_id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    date_of_birth = Column(Date, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.department_id", ondelete="CASCADE"), nullable=False)
    enrollment_year = Column(Integer, nullable=False)
    
    # Relationships
    department = relationship("Department", back_populates="students")
    enrollments = relationship("Enrollment", back_populates="student", cascade="all, delete-orphan")

class Course(Base):
    __tablename__ = "courses"
    
    course_id = Column(Integer, primary_key=True, autoincrement=True)
    course_name = Column(String(150), nullable=False)
    course_code = Column(String(20), unique=True, nullable=False)
    credits = Column(Integer, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.department_id", ondelete="CASCADE"), nullable=False)
    max_seats = Column(Integer, default=60)
    
    # Relationships
    department = relationship("Department", back_populates="courses")
    enrollments = relationship("Enrollment", back_populates="course", cascade="all, delete-orphan")

class Professor(Base):
    __tablename__ = "professors"
    
    professor_id = Column(Integer, primary_key=True, autoincrement=True)
    prof_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.department_id", ondelete="CASCADE"), nullable=False)
    salary = Column(Numeric(10, 2), nullable=False)
    
    # Relationships
    department = relationship("Department", back_populates="professors")

class Enrollment(Base):
    __tablename__ = "enrollments"
    
    enrollment_id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("students.student_id", ondelete="CASCADE"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.course_id", ondelete="CASCADE"), nullable=False)
    enrollment_date = Column(Date, nullable=False)
    grade = Column(String(2), nullable=True)
    
    __table_args__ = (
        CheckConstraint("grade IN ('A', 'B', 'C', 'D', 'F')", name="chk_grade"),
    )
    
    # Relationships
    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")

# Auto-create tables on import or execution
Base.metadata.create_all(engine)
