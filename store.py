import sqlite3

DB = "results.db"


def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY, run_id TEXT, name TEXT,
            instrument TEXT, reading REAL,
            min_value REAL, max_value REAL, status TEXT)""")


def save_result(run_id, step, reading, status):
    with sqlite3.connect(DB) as conn:
        conn.execute(
            "INSERT INTO results (run_id, name, instrument, reading, "
            "min_value, max_value, status) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (run_id, step["name"], step["instrument"], reading,
             step["min"], step["max"], status))

def get_run(run_id):
    with sqlite3.connect(DB) as conn:
        return conn.execute(
            "SELECT name, reading, status FROM results WHERE run_id = ?",
            (run_id,)).fetchall()


if __name__ == "__main__":
    for row in get_run("2026-12-26T15:36:44.611045"):
        print(row)