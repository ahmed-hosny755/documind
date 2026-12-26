import hashlib
import hmac
import secrets
import sqlite3
import time
from contextlib import closing

from src.config import DB_NAME

TOKEN_LIFETIME = 8 * 60 * 60
ROLES = ("admin", "employee")


def _query(sql, params=(), db_name=DB_NAME):
    with closing(sqlite3.connect(db_name)) as conn, conn:
        return conn.execute(sql, params).fetchone()


def init_auth(db_name=DB_NAME):
    _query("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, salt BLOB, password BLOB, role TEXT)", db_name=db_name)
    _query("CREATE TABLE IF NOT EXISTS sessions (token TEXT PRIMARY KEY, username TEXT, expires REAL)", db_name=db_name)


def _hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)


def create_user(username, password, role, db_name=DB_NAME):
    if role not in ROLES:
        raise ValueError("role must be admin or employee")
    if len(password) < 8:
        raise ValueError("password must be at least 8 characters")
    salt = secrets.token_bytes(16)
    _query("INSERT INTO users VALUES (?, ?, ?, ?)",
           (username, salt, _hash_password(password, salt), role), db_name)


def login(username, password, db_name=DB_NAME):
    row = _query("SELECT salt, password FROM users WHERE username = ?", (username,), db_name)
    if not row or not hmac.compare_digest(row[1], _hash_password(password, row[0])):
        return None
    token = secrets.token_urlsafe(32)
    _query("INSERT INTO sessions VALUES (?, ?, ?)",
           (hashlib.sha256(token.encode()).hexdigest(), username, time.time() + TOKEN_LIFETIME), db_name)
    return token


def get_user(token, db_name=DB_NAME):
    row = _query(
        "SELECT u.username, u.role FROM sessions s JOIN users u ON u.username = s.username "
        "WHERE s.token = ? AND s.expires > ?",
        (hashlib.sha256(token.encode()).hexdigest(), time.time()), db_name)
    return {"username": row[0], "role": row[1]} if row else None