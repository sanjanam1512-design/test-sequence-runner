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
            (run_id, step.get("name", "Unnamed step"),
             step.get("instrument"), reading,
             step.get("min"), step.get("max"), status))

def get_run(run_id):
    with sqlite3.connect(DB) as conn:
        return conn.execute(
            "SELECT name, reading, min_value, max_value, status "
            "FROM results WHERE run_id = ?",
            (run_id,)).fetchall()

def list_runs():
    with sqlite3.connect(DB) as conn:
        rows = conn.execute(
            "SELECT DISTINCT run_id FROM results ORDER BY run_id DESC"
        ).fetchall()
    return [row[0] for row in rows]

if __name__ == "__main__":
    runs = list_runs()
    for number, run_id in enumerate(runs, start=1):
        print(number, run_id)

    if runs:
        print("Latest run:")
        for row in get_run(runs[0]):
            print(row)