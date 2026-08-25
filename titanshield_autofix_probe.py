import sqlite3

def get_user(conn, uid):
    q = "SELECT * FROM users WHERE id = ?"
    cur.execute(q, (uid,))
    cur = conn.cursor()
    cur.execute(q)
    return cur.fetchone()
