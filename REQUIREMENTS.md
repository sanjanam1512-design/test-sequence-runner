# Requirements

- R1: The user can load test steps from a JSON file.
- R2: The program marks a step PASS if its reading is within the minimum and maximum (inclusive), otherwise FAIL.
- R3: If the test file is missing or has invalid JSON, the program shows a clear message and stops without crashing.
- R4: If a step names an unknown instrument, that step is marked ERROR and the remaining steps still run.
- R5: The overall result is PASS only if every step passes, otherwise FAIL.
- R6: Each result is saved to SQLite as soon as its step finishes.
- R7: The user can view results from earlier runs.
- R8: The report shows each step's name, reading, limits and status, plus the overall result.
- R9: The program produces simulated readings, since no real hardware is connected.