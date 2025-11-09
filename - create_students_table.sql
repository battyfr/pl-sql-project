
CREATE DATABASE student_db;

CREATE TABLE students (
    roll_no INT PRIMARY KEY,        
    name VARCHAR(100) NOT NULL,
    age INT,
    course VARCHAR(100)
);
select * from students;
