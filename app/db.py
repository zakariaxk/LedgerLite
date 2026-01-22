import os
import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "ledgerlite.db"
DB_PATH = Path(os.environ.get("LEDGERLITE_DB_PATH", str(DEFAULT_DB_PATH)))

def get_connection() -> sqlite3.Connection:
    """open sqlite connection to db file 
    row_factory set to sqlite3.Row for dict-like rows: row["account_id"] instead of row[0]"""

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row 
    return conn

def init_db() -> None:
    """ create tables if they dont exist
    idempotent, safe to call multiple times """

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """ 
        CREATE TABLE IF NOT EXISTS accounts (
        account_id TEXT PRIMARY KEY,
        daily_limit_cents INTEGER NOT NULL,
        created_at TEXT NOT NULL
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS transactions (
        transaction_id TEXT PRIMARY KEY,
        account_id TEXT NOT NULL,
        type TEXT NOT NULL CHECK (type IN ('deposit', 'withdraw')),
        amount_cents INTEGER NOT NULL CHECK (amount_cents > 0),
        created_at TEXT NOT NULL,
        FOREIGN KEY (account_id) REFERENCES accounts(account_id)
        )
        """
    )

    conn.commit()
    conn.close()
