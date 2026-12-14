import sqlite3

def user_login(user: str, passwd: str) -> str:
    query = "SELECT 1 FROM users WHERE username = ? AND password = ?"

    with sqlite3.connect("database.db") as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user, passwd))
        result = cursor.fetchone()

    if result:
        return "ACCESS ALLOWED"
        
    return "ACCESS DENIED"