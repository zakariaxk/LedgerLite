from app.db import get_connection, init_db

def test_init_db_creates_tables():
    init_db()

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='accounts'")
    accounts = cur.fetchone()

    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='transactions'")
    transactions = cur.fetchone()

    conn.close()

    assert accounts is not None
    assert transactions is not None