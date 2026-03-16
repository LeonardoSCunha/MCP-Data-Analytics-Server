import sqlite3

def analyze_sales(db_path: str) -> dict:
    con = sqlite3.connect(db_path)
    total = con.execute("SELECT SUM(amount) FROM sales").fetchone()[0] or 0
    count = con.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
    con.close()
    return {"total": total, "count": count, "average": total / count if count else 0}
