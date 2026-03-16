import sqlite3

def list_tables(db_path: str) -> list[str]:
    con = sqlite3.connect(db_path)
    rows = con.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    con.close()
    return [r[0] for r in rows]
