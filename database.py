import json
import os

DATA_FILE = "students.json"

def load_data():
    """Load student data from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_data(data):
    """Save student data to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
