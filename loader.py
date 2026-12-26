import json


def load_steps(path):
    try:
        with open(path) as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Test file not found: {path}")
    except json.JSONDecodeError as error:
        print(f"Invalid JSON in {path}: {error}")
    return None