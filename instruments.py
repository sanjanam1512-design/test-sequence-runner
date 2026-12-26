import random
from abc import ABC, abstractmethod


class Instrument(ABC):
    @abstractmethod
    def read(self) -> float:
        pass


class VoltageSensor(Instrument):
    def read(self) -> float:
        return round(random.uniform(4.5, 5.5), 2)


class TemperatureSensor(Instrument):
    def read(self) -> float:
        return round(random.uniform(15, 70), 2)

class CurrentSensor(Instrument):
    def read(self) -> float:
        return round(random.uniform(0.5, 2.5), 2)


if __name__ == "__main__":
    print("Voltage:", VoltageSensor().read())
    print("Temperature:", TemperatureSensor().read())
    print("Current:", CurrentSensor().read())