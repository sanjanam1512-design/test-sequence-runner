from store import get_run, list_runs


def overall_result(rows):
    if rows and all(row[4] == "PASS" for row in rows):
        return "PASS"
    return "FAIL"


def print_report(run_id):
    rows = get_run(run_id)
    print(f"Run: {run_id}")
    for name, reading, low, high, status in rows:
        value = "-" if reading is None else reading
        print(f"{name:<18} {value:<8} limits {low} to {high}  {status}")
    print("Overall:", overall_result(rows))


if __name__ == "__main__":
    runs = list_runs()
    if runs:
        print_report(runs[0])
    else:
        print("No runs saved yet.")