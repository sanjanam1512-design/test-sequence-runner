from factory import InstrumentFactory


def run_step(step):
    try:
        sensor = InstrumentFactory.create(step["instrument"])
    except ValueError:
        return "ERROR"

    reading = sensor.read()

    if step["min"] <= reading <= step["max"]:
        return "PASS"
    return "FAIL"


if __name__ == "__main__":
    step = {"name": "Output voltage", "instrument": "voltage",
            "min": 4.8, "max": 5.2}
    print(step["name"], run_step(step))