import sqlite3
from pathlib import Path
from datetime import datetime


# Location of the database file
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "database" / "smartfarm.db"


def get_connection():
    """Create a connection to the SQLite database."""

    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create and upgrade the sensor readings table."""

    connection = get_connection()

    # Create the original table if it does not exist
    connection.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            N REAL,
            P REAL,
            K REAL,
            soil_moisture REAL NOT NULL,
            temperature REAL NOT NULL,
            humidity REAL NOT NULL,
            ph REAL NOT NULL,
            rainfall REAL,
            timestamp TEXT NOT NULL
        )
    """)
        # Create farmer accounts table
    connection.execute("""
        CREATE TABLE IF NOT EXISTS farmers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            farm_name TEXT,
            location TEXT,
            created_at TEXT NOT NULL
        )
    """)

    # Check which columns already exist
    cursor = connection.execute("""
        PRAGMA table_info(sensor_readings)
    """)

    existing_columns = {
        row[1] for row in cursor.fetchall()
    }

    # Add new columns if this is an older database
    if "N" not in existing_columns:
        connection.execute(
            "ALTER TABLE sensor_readings ADD COLUMN N REAL"
        )

    if "P" not in existing_columns:
        connection.execute(
            "ALTER TABLE sensor_readings ADD COLUMN P REAL"
        )

    if "K" not in existing_columns:
        connection.execute(
            "ALTER TABLE sensor_readings ADD COLUMN K REAL"
        )

    if "rainfall" not in existing_columns:
        connection.execute(
            "ALTER TABLE sensor_readings ADD COLUMN rainfall REAL"
        )

    connection.commit()
    connection.close()


def save_sensor_data(sensor_data):
    """Save one sensor reading into the database."""

    connection = get_connection()

    connection.execute("""
        INSERT INTO sensor_readings (
            N,
            P,
            K,
            soil_moisture,
            temperature,
            humidity,
            ph,
            rainfall,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        sensor_data.get("N"),
        sensor_data.get("P"),
        sensor_data.get("K"),
        sensor_data["soil_moisture"],
        sensor_data["temperature"],
        sensor_data["humidity"],
        sensor_data["ph"],
        sensor_data.get("rainfall"),
        datetime.now().isoformat()
    ))

    connection.commit()
    connection.close()


def get_latest_sensor_data():
    """Get the most recent sensor reading."""

    connection = get_connection()

    cursor = connection.execute("""
        SELECT *
        FROM sensor_readings
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    return dict(row)


def get_sensor_history(limit=20):
    """Get recent sensor readings from the database."""

    connection = get_connection()

    cursor = connection.execute("""
        SELECT
            id,
            N,
            P,
            K,
            soil_moisture,
            temperature,
            humidity,
            ph,
            rainfall,
            timestamp
        FROM sensor_readings
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    connection.close()

    # Reverse so oldest reading comes first
    rows.reverse()

    return [
        {
            "id": row["id"],
            "N": row["N"],
            "P": row["P"],
            "K": row["K"],
            "soil_moisture": row["soil_moisture"],
            "temperature": row["temperature"],
            "humidity": row["humidity"],
            "ph": row["ph"],
            "rainfall": row["rainfall"],
            "timestamp": row["timestamp"]
        }
        for row in rows
    ]
# ==========================================
# FARMER ACCOUNT FUNCTIONS
# ==========================================

def create_farmer(name, email, password_hash, farm_name, location):
    """Create a new farmer account."""

    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO farmers (
            name,
            email,
            password_hash,
            farm_name,
            location,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        name,
        email,
        password_hash,
        farm_name,
        location,
        datetime.now().isoformat()
    ))

    connection.commit()

    farmer_id = cursor.lastrowid

    connection.close()

    return farmer_id


def get_farmer_by_email(email):
    """Find a farmer using their email."""

    connection = get_connection()

    cursor = connection.execute("""
        SELECT *
        FROM farmers
        WHERE email = ?
    """, (email,))

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    return dict(row)


def get_farmer_by_id(farmer_id):
    """Find a farmer using their ID."""

    connection = get_connection()

    cursor = connection.execute("""
        SELECT
            id,
            name,
            email,
            farm_name,
            location,
            created_at
        FROM farmers
        WHERE id = ?
    """, (farmer_id,))

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    return dict(row)