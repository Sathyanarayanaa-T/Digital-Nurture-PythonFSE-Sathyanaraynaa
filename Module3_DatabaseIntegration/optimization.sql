-- PostgreSQL Database Optimization Script
-- File: Module3_DatabaseIntegration/optimization.sql

-- ============================================================================
-- 1. Index Creation
-- ============================================================================

-- Query 1: B-Tree Index on students.enrollment_year
-- Speeds up filtering/sorting students by their year of enrollment.
CREATE INDEX idx_students_enrollment_year ON students(enrollment_year);

-- Query 2: Composite UNIQUE Index on enrollments(student_id, course_id)
-- Enforces data integrity at the database level so that a student cannot enroll in the same course twice, 
-- and speeds up lookups combining these two columns.
CREATE UNIQUE INDEX idx_enrollments_student_course ON enrollments(student_id, course_id);

-- Query 3: Partial Index on enrollments(student_id) WHERE grade IS NULL
-- Speeds up queries searching for pending/ungraded course enrollments for students 
-- without indexing graded records, which saves disk space and write overhead.
CREATE INDEX idx_enrollments_student_ungraded ON enrollments(student_id) WHERE grade IS NULL;


-- ============================================================================
-- 2. ORM N+1 Query Problem Explanation & Solutions
-- ============================================================================

/*
--- ORM N+1 QUERY PROBLEM EXPLANATION ---

1. How the N+1 Problem Occurs:
   The N+1 problem occurs when an Object-Relational Mapper (ORM) executes 1 query to fetch a parent entity 
   (e.g., retrieving a list of N students) and then executes N additional individual queries to fetch a 
   related entity for each parent record (e.g., retrieving the department details or enrollments for each 
   of the N students).
   
   Example in Pseudo-ORM:
       students = ORM.query("SELECT * FROM students")  -- 1 Query (Returns N students)
       for student in students:
           print(student.department.dept_name)         -- N Queries (Retrieves department for each student)
   
   Total Queries executed = 1 + N. This results in heavy network overhead and database load.

2. How to Fix it with Eager Loading:
   Eager loading instructs the ORM to fetch the associated records along with the main query in a single 
   database round-trip (usually via SQL JOINs or a subquery/SELECT-IN strategy).
   
   Solutions by framework/ORM:
   - Django ORM: Use select_related() (for foreign keys using SQL JOIN) or prefetch_related() (for many-to-many/one-to-many).
       students = Student.objects.select_related('department').all()
   
   - Hibernate / JPA: Use `JOIN FETCH` in JPQL or set `EntityGraph`.
       SELECT s FROM Student s JOIN FETCH s.department
   
   - ActiveRecord (Ruby on Rails): Use includes().
       students = Student.includes(:department).all()
       
   - Sequelize (Node.js): Use include.
       Student.findAll({ include: [Department] })
*/
