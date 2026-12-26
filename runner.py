from factory import InstrumentFactory


def run_step(step):
    try:
        sensor = InstrumentFactory.create(step["instrument"])
    except ValueError:
        return "ERROR",None

    reading = sensor.read()

    if step["min"] <= reading <= step["max"]:
        return "PASS",reading
    return "FAIL",reading

def run_all(steps):
    overall = "PASS"
    for step in steps:
        status, reading = run_step(step)
        print(step["name"], reading, status)
        if status != "PASS":
            overall = "FAIL"
    print("Overall:", overall)

if __name__ == "__main__":
    steps = [
        {"name": "Output voltage", "instrument": "voltage", "min": 4.8, "max": 5.2},
        {"name": "Air pressure", "instrument": "pressure", "min": 1, "max": 2},
        {"name": "Load current", "instrument": "current", "min": 1.0, "max": 2.0},
    ]
    run_all(steps)