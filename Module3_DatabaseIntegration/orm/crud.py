import datetime
from sqlalchemy.orm import sessionmaker, joinedload
from models import engine, Base, Department, Student, Course, Enrollment

# Re-initialize/clear the tables on execution to ensure the script is 
# fully re-runnable without UNIQUE constraint violations.
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

# Set up the sessionmaker
Session = sessionmaker(bind=engine)
session = Session()

try:
    print("--- 1. Inserting Data (Department and Course first for FK constraints) ---")
    
    # Insert a base department and course so the foreign keys resolve successfully
    dept = Department(
        dept_name="Computer Science",
        head_of_dept="Dr. Ramesh Kumar",
        budget=850000.00
    )
    session.add(dept)
    session.flush()
    
    course = Course(
        course_name="DSA",
        course_code="CS101",
        credits=4,
        department_id=dept.department_id
    )
    session.add(course)
    session.flush()
    
    # Insert a new Student (as requested)
    new_student = Student(
        first_name="Arjun",
        last_name="Mehta",
        email="arjun.mehta@example.com",
        date_of_birth=datetime.date(2004, 5, 15),
        department_id=dept.department_id,
        enrollment_year=2022
    )
    session.add(new_student)
    session.flush()
    print(f"Inserted new Student: {new_student.first_name} {new_student.last_name} (ID: {new_student.student_id})")
    
    # Insert a new Enrollment (as requested)
    new_enrollment = Enrollment(
        student_id=new_student.student_id,
        course_id=course.course_id,
        enrollment_date=datetime.date(2022, 9, 1),
        grade="A"
    )
    session.add(new_enrollment)
    session.flush()
    print(f"Inserted new Enrollment: Student ID {new_enrollment.student_id} -> Course ID {new_enrollment.course_id}")
    
    # Commit the transaction
    session.commit()
    print("Seeding transaction committed successfully!")
    
except Exception as e:
    session.rollback()
    print(f"Error during insertion: {e}")
    raise

try:
    print("\n--- 2. Querying Enrollments with Eager Loading (Fixing N+1 Problem) ---")
    
    # EAGER LOADING & N+1 PROBLEM EXPLANATION:
    # ----------------------------------------
    # The N+1 query problem occurs when an application fetches a list of parent records (e.g., N enrollments) 
    # and then, during iteration, queries the database for each parent's associated children/parents 
    # (e.g., fetching Student details and Course details for each enrollment).
    # This results in 1 initial query to get all enrollments, plus N subsequent queries to fetch student/course info.
    #
    # FIX: Eager Loading using joinedload() instructs SQLAlchemy to fetch both the Enrollment 
    # and the related Student and Course records in a single database round-trip using SQL JOINs.
    
    # Fetch all enrollments using joinedload for eager loading
    enrollments = (
        session.query(Enrollment)
        .options(
            joinedload(Enrollment.student),
            joinedload(Enrollment.course)
        )
        .all()
    )
    
    # Looping over the results now uses the preloaded models from memory, triggering 0 extra SQL queries.
    for e in enrollments:
        print(f"- Student: {e.student.first_name} {e.student.last_name} | Course: {e.course.course_name} | Grade: {e.grade}")

finally:
    session.close()
