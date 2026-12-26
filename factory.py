from instruments import VoltageSensor, TemperatureSensor


class InstrumentFactory:
    _instruments = {
        "voltage": VoltageSensor,
        "temperature": TemperatureSensor,
    }

    @classmethod
    def create(cls, name):
        if name not in cls._instruments:
            raise ValueError(f"Unknown instrument: {name}")
        return cls._instruments[name]()


if __name__ == "__main__":
    for name in ["voltage", "temperature", "pressure"]:
        try:
            sensor = InstrumentFactory.create(name)
            print(name, sensor.read())
        except ValueError as error:
            print(error)