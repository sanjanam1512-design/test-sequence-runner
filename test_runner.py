import unittest
from unittest.mock import patch
from runner import run_step

STEP = {"name": "V", "instrument": "voltage", "min": 4.8, "max": 5.2}


class FakeSensor:
    def __init__(self, value):
        self.value = value

    def read(self):
        return self.value


class TestRunStep(unittest.TestCase):
    def check(self, value, expected):
        with patch("runner.InstrumentFactory.create",
                   return_value=FakeSensor(value)):
            self.assertEqual(run_step(STEP), (expected, value))

    def test_minimum_passes(self):
        self.check(4.8, "PASS")

    def test_maximum_passes(self):
        self.check(5.2, "PASS")

    def test_below_minimum_fails(self):
        self.check(4.79, "FAIL")

    def test_above_maximum_fails(self):
        self.check(5.21, "FAIL")

    def test_missing_max_is_error(self):
        step = {"name": "V", "instrument": "voltage", "min": 4.8}
        self.assertEqual(run_step(step), ("ERROR", None))

if __name__ == "__main__":
    unittest.main()