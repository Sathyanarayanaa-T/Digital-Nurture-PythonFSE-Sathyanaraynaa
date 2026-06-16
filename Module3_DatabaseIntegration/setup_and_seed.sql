-- PostgreSQL Setup and Seed Script for Student Course Registration System (college_db)
-- File: Module3_DatabaseIntegration/setup_and_seed.sql

-- ==========================================
-- 1. DDL & Schema Creation (Initial Schema)
-- ==========================================

-- Clean up existing tables if they exist to ensure re-runnability
DROP TABLE IF EXISTS enrollments CASCADE;
DROP TABLE IF EXISTS professors CASCADE;
DROP TABLE IF EXISTS students CASCADE;
DROP TABLE IF EXISTS courses CASCADE;
DROP TABLE IF EXISTS departments CASCADE;

-- Create departments table
CREATE TABLE departments (
    department_id SERIAL PRIMARY KEY,
    dept_name VARCHAR(100) NOT NULL,
    hod_name VARCHAR(100) NOT NULL,
    budget DECIMAL(12,2) NOT NULL
);

-- Create students table
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    date_of_birth DATE NOT NULL,
    department_id INT NOT NULL,
    enrollment_year INT NOT NULL,
    CONSTRAINT fk_student_department FOREIGN KEY (department_id) 
        REFERENCES departments(department_id) ON DELETE CASCADE
);

-- Create courses table
CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(150) NOT NULL,
    course_code VARCHAR(20) UNIQUE NOT NULL,
    credits INT NOT NULL,
    department_id INT NOT NULL,
    CONSTRAINT fk_course_department FOREIGN KEY (department_id) 
        REFERENCES departments(department_id) ON DELETE CASCADE
);

-- Create professors table
CREATE TABLE professors (
    professor_id SERIAL PRIMARY KEY,
    prof_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department_id INT NOT NULL,
    salary DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_professor_department FOREIGN KEY (department_id) 
        REFERENCES departments(department_id) ON DELETE CASCADE
);

-- Create enrollments table
CREATE TABLE enrollments (
    enrollment_id SERIAL PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrollment_date DATE NOT NULL,
    grade CHAR(2) NULL,
    CONSTRAINT fk_enrollment_student FOREIGN KEY (student_id) 
        REFERENCES students(student_id) ON DELETE CASCADE,
    CONSTRAINT fk_enrollment_course FOREIGN KEY (course_id) 
        REFERENCES courses(course_id) ON DELETE CASCADE,
    CONSTRAINT chk_grade CHECK (grade IN ('A', 'B', 'C', 'D', 'F') OR grade IS NULL)
);

-- ==========================================
-- 2. ALTER TABLE Operations
-- ==========================================

-- Add a column max_seats (INT DEFAULT 60) to courses
ALTER TABLE courses ADD COLUMN max_seats INT DEFAULT 60;

-- Rename hod_name to head_of_dept in departments
ALTER TABLE departments RENAME COLUMN hod_name TO head_of_dept;

-- ==========================================
-- 3. Data Seeding (At least 5 rows per table)
-- ==========================================

-- Seed departments (5 departments)
INSERT INTO departments (dept_name, head_of_dept, budget) VALUES
('CS', 'Dr. Ramesh Kumar', 850000.00),
('Electronics', 'Dr. Priya Nair', 620000.00),
('Mechanical', 'Dr. Suresh Iyer', 540000.00),
('Civil', 'Dr. Ananya Sharma', 430000.00),
('Chemical', 'Dr. Rajesh Sen', 480000.00);

-- Seed students (9 students)
INSERT INTO students (first_name, last_name, email, date_of_birth, department_id, enrollment_year) VALUES
('Arjun', 'Mehta', 'arjun.mehta@example.com', '2004-05-15', (SELECT department_id FROM departments WHERE dept_name = 'CS'), 2022),
('Priya', 'Suresh', 'priya.suresh@example.com', '2004-08-22', (SELECT department_id FROM departments WHERE dept_name = 'CS'), 2022),
('Rohan', 'Verma', 'rohan.verma@example.com', '2003-11-10', (SELECT department_id FROM departments WHERE dept_name = 'Electronics'), 2021),
('Sneha', 'Patel', 'sneha.patel@example.com', '2005-02-28', (SELECT department_id FROM departments WHERE dept_name = 'Mechanical'), 2023),
('Vikram', 'Das', 'vikram.das@example.com', '2004-01-19', (SELECT department_id FROM departments WHERE dept_name = 'CS'), 2022),
('Kavya', 'Menon', 'kavya.menon@example.com', '2003-09-05', (SELECT department_id FROM departments WHERE dept_name = 'Electronics'), 2021),
('Aditya', 'Singh', 'aditya.singh@example.com', '2005-07-12', (SELECT department_id FROM departments WHERE dept_name = 'Civil'), 2023),
('Deepika', 'Rao', 'deepika.rao@example.com', '2004-12-03', (SELECT department_id FROM departments WHERE dept_name = 'CS'), 2022),
('Neha', 'Sharma', 'neha.sharma@example.com', '2005-04-10', (SELECT department_id FROM departments WHERE dept_name = 'Chemical'), 2023);

-- Seed courses (6 courses)
INSERT INTO courses (course_name, course_code, credits, department_id) VALUES
('DSA', 'CS101', 4, (SELECT department_id FROM departments WHERE dept_name = 'CS')),
('DBMS', 'CS102', 3, (SELECT department_id FROM departments WHERE dept_name = 'CS')),
('OOP', 'CS103', 4, (SELECT department_id FROM departments WHERE dept_name = 'CS')),
('Circuit Theory', 'EC101', 3, (SELECT department_id FROM departments WHERE dept_name = 'Electronics')),
('Thermodynamics', 'ME101', 3, (SELECT department_id FROM departments WHERE dept_name = 'Mechanical')),
('Fluid Mechanics', 'CH101', 3, (SELECT department_id FROM departments WHERE dept_name = 'Chemical'));

-- Seed professors (6 professors)
INSERT INTO professors (prof_name, email, department_id, salary) VALUES
('Dr. Anand Krishnan', 'anand.krishnan@college.edu', (SELECT department_id FROM departments WHERE dept_name = 'CS'), 95000.00),
('Dr. Meena Pillai', 'meena.pillai@college.edu', (SELECT department_id FROM departments WHERE dept_name = 'CS'), 88000.00),
('Dr. Sunil Rajan', 'sunil.rajan@college.edu', (SELECT department_id FROM departments WHERE dept_name = 'Electronics'), 82000.00),
('Dr. Latha Gopal', 'latha.gopal@college.edu', (SELECT department_id FROM departments WHERE dept_name = 'Mechanical'), 79000.00),
('Dr. Kartik Bose', 'kartik.bose@college.edu', (SELECT department_id FROM departments WHERE dept_name = 'Civil'), 76000.00),
('Dr. Rajesh Sen', 'rajesh.sen@college.edu', (SELECT department_id FROM departments WHERE dept_name = 'Chemical'), 83000.00);

-- Seed enrollments (11 enrollments)
INSERT INTO enrollments (student_id, course_id, enrollment_date, grade) VALUES
(
    (SELECT student_id FROM students WHERE email = 'arjun.mehta@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'CS101'),
    '2022-09-01',
    'A'
),
(
    (SELECT student_id FROM students WHERE email = 'arjun.mehta@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'CS102'),
    '2022-09-01',
    'B'
),
(
    (SELECT student_id FROM students WHERE email = 'priya.suresh@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'CS101'),
    '2022-09-01',
    'A'
),
(
    (SELECT student_id FROM students WHERE email = 'priya.suresh@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'CS103'),
    '2022-09-01',
    NULL
),
(
    (SELECT student_id FROM students WHERE email = 'rohan.verma@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'EC101'),
    '2021-09-01',
    'C'
),
(
    (SELECT student_id FROM students WHERE email = 'sneha.patel@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'ME101'),
    '2023-09-01',
    'B'
),
(
    (SELECT student_id FROM students WHERE email = 'vikram.das@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'CS101'),
    '2022-09-01',
    'F'
),
(
    (SELECT student_id FROM students WHERE email = 'vikram.das@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'CS102'),
    '2022-09-01',
    NULL
),
(
    (SELECT student_id FROM students WHERE email = 'kavya.menon@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'EC101'),
    '2021-09-01',
    'A'
),
(
    (SELECT student_id FROM students WHERE email = 'deepika.rao@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'CS103'),
    '2022-09-01',
    'B'
),
(
    (SELECT student_id FROM students WHERE email = 'neha.sharma@example.com'),
    (SELECT course_id FROM courses WHERE course_code = 'CH101'),
    '2023-09-01',
    'A'
);
