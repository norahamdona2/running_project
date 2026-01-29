import hashlib
from db import get_conn

def hash_password(pw: str) -> str:
    return hashlib.sha256(pw.encode("utf-8")).hexdigest()

def register_user(username: str, password: str, role: str, full_name: str | None = None) -> bool:
    username = username.strip()
    if not username or not password:
        return False

    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO users(username, password, role) VALUES (?, ?, ?);",
            (username, hash_password(password), role)
        )
        user_id = cur.lastrowid

        if role == "student":
            if not full_name:
                full_name = username
            cur.execute(
                "INSERT INTO students(user_id, full_name) VALUES (?, ?);",
                (user_id, full_name.strip())
            )

        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def login(username: str, password: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, username, role FROM users WHERE username=? AND password=?;",
        (username.strip(), hash_password(password))
    )
    row = cur.fetchone()
    conn.close()
    return row  # None or (id, username, role)