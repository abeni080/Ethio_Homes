
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
os.makedirs(INSTANCE_DIR, exist_ok=True)

DATABASE = os.path.join(INSTANCE_DIR, "ethiohomes.db")


def get_db():
    """Create and return a database connection."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    """Create all EthioHomes database tables."""

    connection = get_db()

    connection.executescript("""

        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            phone TEXT,
            joined TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'buyer'
        );

        CREATE TABLE IF NOT EXISTS properties (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            city TEXT NOT NULL,
            zone TEXT,
            price REAL NOT NULL,
            beds INTEGER,
            baths INTEGER,
            area REAL,
            type TEXT,
            status TEXT,
            year INTEGER,
            quality INTEGER,
            description TEXT,
            image TEXT,
            agent TEXT,
            agent_phone TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            property_id TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(user_id, property_id),
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY(property_id) REFERENCES properties(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS inquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            property_id TEXT NOT NULL,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE SET NULL,
            FOREIGN KEY(property_id) REFERENCES properties(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS property_images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            property_id TEXT NOT NULL,
            image_path TEXT NOT NULL,
            is_primary INTEGER DEFAULT 0,
            FOREIGN KEY(property_id) REFERENCES properties(id) ON DELETE CASCADE
        );
    """)

    columns = [
        row[1] for row in connection.execute(
            "PRAGMA table_info(properties)"
        )
    ]

    if "image" not in columns:
        connection.execute("ALTER TABLE properties ADD COLUMN image TEXT")

    connection.commit()
    connection.close()

    print("EthioHomes database initialized successfully.")
