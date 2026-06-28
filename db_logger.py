"""
Logs every prediction request + result to a local SQLite DB (predictions.db).

To move this to AWS RDS later: just replace `get_connection()` with a
psycopg2/mysql-connector connection using your RDS endpoint, and keep
the rest of the logic (insert statement) the same.
"""
import sqlite3
import os
from datetime import datetime, timezone

DB_PATH = os.path.join(os.path.dirname(__file__), "predictions.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            age INTEGER,
            weight REAL,
            height REAL,
            income_lpa REAL,
            smoker INTEGER,
            city TEXT,
            occupation TEXT,
            predicted_category TEXT,
            confidence REAL
        )
    """)
    conn.commit()
    conn.close()


def log_prediction(user_input: dict, prediction: dict):
    """user_input: the raw UserInput dict (from data.dict()); prediction: predict_output() result"""
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO predictions (
                timestamp, age, weight, height, income_lpa, smoker,
                city, occupation, predicted_category, confidence
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            datetime.now(timezone.utc).isoformat(),
            user_input.get("age"),
            user_input.get("weight"),
            user_input.get("height"),
            user_input.get("income_lpa"),
            int(user_input.get("smoker", False)),
            user_input.get("city"),
            user_input.get("occupation"),
            prediction.get("predicted_category"),
            prediction.get("confidence"),
        ))
        conn.commit()
        conn.close()
    except Exception as e:
        # logging failure should never crash a prediction request
        print(f"[db_logger] Failed to log prediction: {e}")


init_db()
