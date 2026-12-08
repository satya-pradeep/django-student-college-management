-- 1. Ensure 'code' in college_db.colleges_college is UNIQUE
ALTER TABLE college_db.colleges_college
MODIFY COLUMN code VARCHAR(10) NOT NULL,
ADD UNIQUE (code);

-- 2. Add the matching 'code' column to student_db.students_student
ALTER TABLE student_db.students_student
ADD COLUMN code VARCHAR(10);

-- 3. Connect both tables via a Foreign Key on 'code'
ALTER TABLE student_db.students_student
ADD CONSTRAINT fk_student_college_code
FOREIGN KEY (code) REFERENCES college_db.colleges_college(code)
ON UPDATE CASCADE
ON DELETE SET NULL;

-- Assign GITAM ('VS01')
UPDATE student_db.students_student 
SET code = 'VS01' 
WHERE id IN (1, 2, 6, 8);

-- Assign Raghu ('RG02')
UPDATE student_db.students_student 
SET code = 'RG02' 
WHERE id IN (3, 4, 7);

-- Assign GMR ('GM03')
UPDATE student_db.students_student 
SET code = 'GM03' 
WHERE id IN (10, 11);

-- Get Which Student Belongs to Which College
SELECT 
    s.id AS student_id,
    s.name AS student_name,
    s.age,
    s.course,
    s.code AS college_code,
    c.name AS college_name,
    c.location
FROM student_db.students_student s
LEFT JOIN college_db.colleges_college c 
    ON s.code = c.code;


-- Count How Many Students Are in Each College
SELECT 
    c.code AS college_code,
    c.name AS college_name,
    c.location,
    COUNT(s.id) AS total_students
FROM college_db.colleges_college c
LEFT JOIN student_db.students_student s 
    ON c.code = s.code
GROUP BY c.code, c.name, c.location;






