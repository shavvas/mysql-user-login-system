import mysql.connector

password = input("Enter your MySQL root password: ")

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password
)

cur = conn.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS SHavasLogins")

cur.execute("USE SHavasLogins")

cur.execute("""
CREATE TABLE IF NOT EXISTS User (
    userId INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100),
    access_level VARCHAR(10)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Login (
    loginId INT PRIMARY KEY AUTO_INCREMENT,
    userId INT UNIQUE,
    username VARCHAR(50),
    password VARCHAR(255),
    FOREIGN KEY (userId) REFERENCES User(userId)
)
""")

cur.execute("""
INSERT INTO User (
    first_name,
    last_name,
    email,
    access_level
)
VALUES (
    %s, %s, %s, %s
)
""", (
    "Jane",
    "Doe",
    "jane@example.com",
    "admin"
))

conn.commit()

user_id = cur.lastrowid

cur.execute("""
INSERT INTO Login (
    userId,
    username,
    password
)
VALUES (
    %s, %s, %s
)
""", (
    user_id,
    "janedoe",
    "encryptedpass123"
))

conn.commit()

cur.execute("SELECT * FROM User")
print("User Table:")
for row in cur.fetchall():
    print(row)

cur.execute("SELECT * FROM Login")
print("Login Table:")
for row in cur.fetchall():
    print(row)

cur.execute("""
UPDATE User
SET email = %s
WHERE userId = %s
""", (
    "jane.doe@college.edu",
    user_id
))

conn.commit()

cur.execute("DELETE FROM Login WHERE userId = %s", (user_id,))
cur.execute("DELETE FROM User WHERE userId = %s", (user_id,))
conn.commit()

cur.close()
conn.close()
