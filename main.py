import sqlite3

if __name__ == "__main__":
    try:
        multiple_records = [
            ("Bob", "bob@example.com"),
            ("Charlie", "charlie@example.com"),
            ("Diana", "diana@example.com")
        ]
        with sqlite3.connect("users.db") as connection:
            # Connection with cursor and context manager
            cursor = connection.cursor()
            # Create table, insert records, query data and delete table
            cursor.execute("DROP TABLE IF EXISTS users")
            cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT)")
            cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Alice", "alice@example.com"))
            cursor.executemany("INSERT INTO users (name, email) VALUES (?, ?)", multiple_records)
            # Push changes to the database
            connection.commit()
            # Query all users
            cursor.execute("SELECT * FROM users")
            # user = cursor.fetchone()
            # Get all users
            users = cursor.fetchall()
            # Create a list of users from the fetched data
            users_all = [user for user in users]
            # print("User:", user)
            print("All users:", users_all)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if cursor:
            connection.close()