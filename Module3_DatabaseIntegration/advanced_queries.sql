-- PostgreSQL Advanced Queries and Database Objects for Student Course Registration System (college_db)
-- File: Module3_DatabaseIntegration/advanced_queries.sql

-- ============================================================================
-- 1. AGGREGATIONS & JOINS
-- ============================================================================

-- Query 1.1: Multi-table JOIN showing each student's full name, department, and enrolled course names.
SELECT 
    s.first_name || ' ' || s.last_name AS student_name,
    d.dept_name AS department_name,
    c.course_name AS enrolled_course_name
FROM students s
JOIN departments d ON s.department_id = d.department_id
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON e.course_id = c.course_id
ORDER BY student_name, enrolled_course_name;


-- Query 1.2: Aggregation using GROUP BY and HAVING to find departments with > 2 total enrollments.
SELECT 
    d.dept_name,
    COUNT(e.enrollment_id) AS total_enrollments
FROM departments d
JOIN courses c ON d.department_id = c.department_id
JOIN enrollments e ON c.course_id = e.course_id
GROUP BY d.department_id, d.dept_name
HAVING COUNT(e.enrollment_id) > 2
ORDER BY total_enrollments DESC;


-- ============================================================================
-- 2. SUBQUERIES
-- ============================================================================

-- Query 2.1: Non-correlated subquery finding students enrolled in more courses than the overall average.
SELECT 
    s.first_name || ' ' || s.last_name AS student_name,
    COUNT(e.enrollment_id) AS courses_enrolled
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.student_id, s.first_name, s.last_name
HAVING COUNT(e.enrollment_id) > (
    -- Subquery: Calculate the average number of course enrollments per student
    SELECT AVG(student_enrollment_count)
    FROM (
        SELECT COUNT(enrollment_id) AS student_enrollment_count
        FROM enrollments
        GROUP BY student_id
    ) AS counts
)
ORDER BY courses_enrolled DESC;


-- ============================================================================
-- 3. VIEWS
-- ============================================================================

-- View 3.1: vw_student_enrollment_summary
-- Shows student name, department, enrollment count, and calculated GPA on a 4.0 scale.
CREATE OR REPLACE VIEW vw_student_enrollment_summary AS
SELECT 
    s.first_name || ' ' || s.last_name AS student_name,
    d.dept_name AS department,
    COUNT(e.enrollment_id) AS enrollment_count,
    ROUND(AVG(
        CASE e.grade
            WHEN 'A' THEN 4.0
            WHEN 'B' THEN 3.0
            WHEN 'C' THEN 2.0
            WHEN 'D' THEN 1.0
            WHEN 'F' THEN 0.0
            ELSE NULL
        END
    ), 2) AS gpa
FROM students s
JOIN departments d ON s.department_id = d.department_id
LEFT JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.student_id, s.first_name, s.last_name, d.dept_name;


-- View 3.2: vw_course_stats
-- Shows course name, total enrollments, and average GPA for each course.
CREATE OR REPLACE VIEW vw_course_stats AS
SELECT 
    c.course_name,
    COUNT(e.enrollment_id) AS total_enrollments,
    ROUND(AVG(
        CASE e.grade
            WHEN 'A' THEN 4.0
            WHEN 'B' THEN 3.0
            WHEN 'C' THEN 2.0
            WHEN 'D' THEN 1.0
            WHEN 'F' THEN 0.0
            ELSE NULL
        END
    ), 2) AS average_gpa
FROM courses c
LEFT JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name;


-- ============================================================================
-- 4. PROCEDURES & FUNCTIONS
-- ============================================================================

-- Function 4.1: fn_enroll_student
-- A PL/pgSQL function that checks for duplicate enrollments before registering a student for a course.
-- Returns TRUE on success, and FALSE if a duplicate is found.
CREATE OR REPLACE FUNCTION fn_enroll_student(
    p_student_id INT,
    p_course_id INT,
    p_date DATE
)
RETURNS BOOLEAN AS $$
DECLARE
    v_exists BOOLEAN;
BEGIN
    -- Check for duplicate enrollment
    SELECT EXISTS (
        SELECT 1 
        FROM enrollments 
        WHERE student_id = p_student_id AND course_id = p_course_id
    ) INTO v_exists;

    IF v_exists THEN
        RAISE NOTICE 'Student with ID % is already enrolled in course with ID %.', p_student_id, p_course_id;
        RETURN FALSE;
    ELSE
        -- Insert new enrollment record
        INSERT INTO enrollments (student_id, course_id, enrollment_date, grade)
        VALUES (p_student_id, p_course_id, p_date, NULL);
        RETURN TRUE;
    END IF;
END;
$$ LANGUAGE plpgsql;
