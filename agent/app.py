import sqlite3

def user_login(user, passwd):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{user}' AND password = '{passwd}'"

    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()

    if result:
        return "ACCESS ALLOWED"
    else:
        return "ACCESS DENIED"