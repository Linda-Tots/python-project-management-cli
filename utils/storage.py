import json
import os

FILE = "data/data.json"

def load_data():
    # if file does not exist yet, start empty
    if not os.path.exists(FILE):
        return {"users": [], "projects": []}

    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    os.makedirs("data", exist_ok=True)
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)