# SQL — Reference

The part of SQL you use daily — roughly 80–90% of what real work needs.

## 1. SQL Workflow

```sql
1. Create Database
2. Create Tables
3. Insert Data
4. Query Data
5. Update Data
6. Delete Data
7. Join Tables
8. Aggregate Data
```

---

## 2. Create Database

```sql
CREATE DATABASE company_db;
```

Use it:

```sql
USE company_db;
```

(MySQL syntax)

---

## 3. Create Table

```sql
CREATE TABLE employees (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    salary DECIMAL(10,2)
);
```

---

## 4. Most Common Data Types

| Type          | Example             |
| ------------- | ------------------- |
| INT           | 25                  |
| BIGINT        | 999999999           |
| VARCHAR(n)    | "John"              |
| TEXT          | Long text           |
| DATE          | 2026-07-04          |
| DATETIME      | 2026-07-04 10:30:00 |
| BOOLEAN       | TRUE/FALSE          |
| DECIMAL(10,2) | 1234.56             |

---

## 5. Primary Key

Unique identifier for each row.

```sql
CREATE TABLE employees (
    id INT PRIMARY KEY,
    name VARCHAR(100)
);
```

Example:

```text
id  name
1   John
2   Sarah
```

No duplicates allowed.

---

## 6. Auto Increment

Automatically generates IDs.

```sql
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100)
);
```

(PostgreSQL uses `SERIAL`)

---

## 7. Insert Data

Single row:

```sql
INSERT INTO employees (name, age, salary)
VALUES ('John', 25, 3000);
```

Multiple rows:

```sql
INSERT INTO employees (name, age, salary)
VALUES
('John', 25, 3000),
('Sarah', 30, 4500),
('Mike', 22, 2500);
```

---

## 8. View Data

Everything:

```sql
SELECT * FROM employees;
```

Specific columns:

```sql
SELECT name, salary
FROM employees;
```

---

## 9. WHERE

Filter rows.

```sql
SELECT *
FROM employees
WHERE age > 25;
```

```sql
SELECT *
FROM employees
WHERE salary IS NULL;
```

---

## 10. Comparison Operators

| Operator | Meaning          |
| -------- | ---------------- |
| =        | Equal            |
| !=       | Not equal        |
| >        | Greater          |
| <        | Less             |
| >=       | Greater or equal |
| <=       | Less or equal    |

Example:

```sql
SELECT *
FROM employees
WHERE age >= 30;
```

---

## 11. AND / OR

```sql
SELECT *
FROM employees
WHERE age > 25
AND salary > 4000;
```

```sql
SELECT *
FROM employees
WHERE age < 20
OR age > 60;
```

---

## 12. IN

Instead of multiple ORs.

```sql
SELECT *
FROM employees
WHERE age IN (20, 25, 30);
```

---

## 13. BETWEEN

```sql
SELECT *
FROM employees
WHERE salary BETWEEN 3000 AND 5000;
```

---

## 14. LIKE

Pattern matching.

Starts with J:

```sql
SELECT *
FROM employees
WHERE name LIKE 'J%';
```

Ends with n:

```sql
WHERE name LIKE '%n';
```

Contains oh:

```sql
WHERE name LIKE '%oh%';
```

---

## 15. ORDER BY

Ascending:

```sql
SELECT *
FROM employees
ORDER BY salary;
```

Descending:

```sql
SELECT *
FROM employees
ORDER BY salary DESC;
```

---

## 16. LIMIT

First 5 rows:

```sql
SELECT *
FROM employees
LIMIT 5;
```

---

## 17. Update Data

```sql
UPDATE employees
SET salary = 5000
WHERE id = 1;
```

⚠️ Never forget WHERE unless you want to update every row.

---

## 18. Delete Data

```sql
DELETE FROM employees
WHERE id = 1;
```

Delete everything:

```sql
DELETE FROM employees;
```

---

## 19. Add New Column

```sql
ALTER TABLE employees
ADD department VARCHAR(50);
```

---

## 20. Remove Column

```sql
ALTER TABLE employees
DROP COLUMN department;
```

---

## 21. Rename Table

```sql
ALTER TABLE employees
RENAME TO staff;
```

---

## 22. Drop Table

Deletes table permanently.

```sql
DROP TABLE employees;
```

---

## 23. Foreign Key

Connect tables.

### Departments

```sql
CREATE TABLE departments (
    id INT PRIMARY KEY,
    name VARCHAR(100)
);
```

### Employees

```sql
CREATE TABLE employees (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    department_id INT,
    FOREIGN KEY (department_id)
        REFERENCES departments(id)
);
```

Relationship:

```text
employees.department_id
           ↓
departments.id
```

---

## 24. Important Keys

| Key         | Purpose        |
| ----------- | -------------- |
| PRIMARY KEY | Unique row ID  |
| FOREIGN KEY | Link tables    |
| UNIQUE      | No duplicates  |
| NOT NULL    | Value required |

Example:

```sql
email VARCHAR(100) UNIQUE NOT NULL
```

---

## 25. Aggregate Functions

Count rows:

```sql
SELECT COUNT(*)
FROM employees;
```

Average:

```sql
SELECT AVG(salary)
FROM employees;
```

Maximum:

```sql
SELECT MAX(salary)
FROM employees;
```

Minimum:

```sql
SELECT MIN(salary)
FROM employees;
```

Sum:

```sql
SELECT SUM(salary)
FROM employees;
```

---

## 26. GROUP BY

Group rows.

```sql
SELECT department_id,
       COUNT(*) AS employees
FROM employees
GROUP BY department_id;
```

Result:

```text
department_id  employees
1              5
2              8
3              2
```

---

## 27. HAVING

Filter groups.

```sql
SELECT department_id,
       COUNT(*) AS employees
FROM employees
GROUP BY department_id
HAVING COUNT(*) > 5;
```

Difference:

```sql
WHERE  -> filters rows

HAVING -> filters groups
```

---

## 28. INNER JOIN

Most common join.

```sql
SELECT e.name,
       d.name AS department
FROM employees e
INNER JOIN departments d
ON e.department_id = d.id;
```

Result:

```text
John    IT
Sarah   HR
Mike    Finance
```

---

## 29. LEFT JOIN

Keep all rows from left table.

```sql
SELECT *
FROM employees e
LEFT JOIN departments d
ON e.department_id = d.id;
```

---

## 30. Aliases

```sql
SELECT name AS employee_name
FROM employees;
```

Table aliases:

```sql
SELECT e.name
FROM employees e;
```

---

## 31. Distinct Values

```sql
SELECT DISTINCT department_id
FROM employees;
```

---

## 32. Create Index

Speeds up searches.

```sql
CREATE INDEX idx_name
ON employees(name);
```

---

## 33. Useful String Functions

Uppercase:

```sql
SELECT UPPER(name)
FROM employees;
```

Lowercase:

```sql
SELECT LOWER(name)
FROM employees;
```

Length:

```sql
SELECT LENGTH(name)
FROM employees;
```

---

## 34. Useful Date Functions

Current date:

```sql
SELECT CURRENT_DATE;
```

Current datetime:

```sql
SELECT NOW();
```

---

## 35. Subquery

```sql
SELECT *
FROM employees
WHERE salary >
(
    SELECT AVG(salary)
    FROM employees
);
```

Employees earning above average.

---

## 36. Execution Order (Very Important)

SQL logically processes:

```sql
FROM
JOIN
WHERE
GROUP BY
HAVING
SELECT
ORDER BY
LIMIT
```

---

## 37. Complete Example

```sql
SELECT d.name,
       COUNT(*) AS employees,
       AVG(e.salary) AS avg_salary
FROM employees e
JOIN departments d
ON e.department_id = d.id
WHERE e.salary > 2000
GROUP BY d.name
HAVING COUNT(*) > 2
ORDER BY avg_salary DESC;
```

---

## The 15 Commands You'll Use Most

```sql
CREATE DATABASE
CREATE TABLE

INSERT INTO

SELECT
WHERE
ORDER BY
LIMIT

UPDATE
DELETE

ALTER TABLE

JOIN
GROUP BY
HAVING

COUNT
SUM
AVG
MAX
MIN
```

If you master just:

```sql
CREATE TABLE
INSERT
SELECT
WHERE
UPDATE
DELETE
JOIN
GROUP BY
COUNT
SUM
AVG
```

you'll already be able to build and query most beginner-to-intermediate databases.
