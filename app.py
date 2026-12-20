import sqlite3

def setup_database():
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO users (username, password) VALUES ('admin', 'training123')"
    )

    return connection

def login(username, password):
    connection = setup_database()
    cursor = connection.cursor()

    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    connection.close()

    return result is not None

if __name__ == "__main__":
    print("Local SQL Injection training application")
    username = input("Username: ")
    password = input("Password: ")

    if login(username, password):
        print("Login successful")
    else:
        print("Invalid credentials")
