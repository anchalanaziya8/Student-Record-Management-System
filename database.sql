CREATE DATABASE student_db;
USE student_db;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    marks INT
);

INSERT INTO students (name, marks) VALUES 
('Anchala Naziya', 95),
('Janu', 80),
('Priyad', 75),
('Hema', 98),
('Rahul', 50);
