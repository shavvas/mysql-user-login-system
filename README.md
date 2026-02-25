# MySQL User Login System (Python)

This project demonstrates how to create and manage a relational database using MySQL and Python.

## Features

- Connects to a local MySQL server
- Creates a database
- Creates two related tables (User and Login)
- Implements foreign key relationships
- Inserts records using parameterized queries
- Performs SELECT, UPDATE, and DELETE operations
- Demonstrates full CRUD lifecycle

## Technologies Used

- Python
- MySQL
- mysql-connector-python

## Database Structure

User Table:
- userId (Primary Key, AUTO_INCREMENT)
- first_name
- last_name
- email
- access_level

Login Table:
- loginId (Primary Key, AUTO_INCREMENT)
- userId (Foreign Key)
- username
- password

## How to Run

1. Install mysql-connector:
   pip install mysql-connector-python

2. Make sure MySQL server is running locally.

3. Run:
   python app.py

4. Enter your MySQL root password when prompted.