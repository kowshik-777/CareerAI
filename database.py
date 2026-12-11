
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "careerai.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                career_goal TEXT,
                resume_skills TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)


def create_user(name, email, password_hash):

    try:
        with get_connection() as conn:
            conn.execute(
                """
                INSERT INTO users (name, email, password_hash)
                VALUES (?, ?, ?)
                """,
                (name, email.lower(), password_hash)
            )
        return True

    except sqlite3.IntegrityError:
        return False


def get_user(email):

    with get_connection() as conn:
        return conn.execute(
            "SELECT id, name, email, password_hash FROM users WHERE email = ?",
            (email.lower(),)
        ).fetchone()


def save_analysis(user_id, career_goal, skills):

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO analysis_history
            (user_id, career_goal, resume_skills)
            VALUES (?, ?, ?)
            """,
            (user_id, career_goal, ", ".join(skills))
        )


def get_analysis_history(user_id):

    with get_connection() as conn:
        return conn.execute(
            """
            SELECT career_goal, resume_skills, created_at
            FROM analysis_history
            WHERE user_id = ?
            ORDER BY created_at DESC
            """,
            (user_id,)
        ).fetchall()
