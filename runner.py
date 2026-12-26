from factory import InstrumentFactory
from loader import load_steps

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
    steps = load_steps("steps.json")
    if steps is not None:
        run_all(steps)