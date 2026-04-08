# 
import json

DATA_FILE = None
def set_data_file(path):
    global DATA_FILE
    DATA_FILE = path

def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def log_expense(expenses):
    data = load_data()
    data["expenses"].extend(expenses)
    save_data(data)

def create_task(task, urgency):
    if not task:
        return

    data = load_data()
    data["tasks"].append({
        "task": task,
        "urgency": urgency,
        "done": False
    })
    save_data(data)