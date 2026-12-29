# Test Sequence Runner

A small Python program that runs test steps on simulated instruments
and records whether each step passes.

## Features
- Loads test steps from a JSON file
- Simulated voltage, temperature and current sensors
- PASS, FAIL or ERROR for each step, plus an overall result
- Saves results to SQLite and shows a report of the latest run
- Logging and unit tests

## How to run
Needs Python 3. 
    python runner.py
    python report.py
    python -m unittest -v
    python -m pip install -r requirements.txt
    python app.py

## Design
- `instruments.py`: abstract `Instrument` class and sensors
- `factory.py`: creates a sensor from its name
- `loader.py`: reads the JSON file
- `runner.py`: runs the steps
- `store.py`: SQLite storage
- `report.py`: prints a run

## Limitations
- Readings are random, not from real hardware
- Steps run one at a time
- No check yet that limits are numbers

## Possible improvements
- Validate value types
- Choose the test file from the command line