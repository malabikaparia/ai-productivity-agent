import json
import os
from datetime import datetime

DATA_DIR = "data"

def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def create_session():
    ensure_data_dir()

    session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = f"{DATA_DIR}/session_{session_id}.json"

    data = {
        "expenses": [],
        "tasks": []
    }

    with open(file_path, "w") as f:
        json.dump(data, f, indent=2)

    return file_path


def list_sessions():
    ensure_data_dir()
    files = os.listdir(DATA_DIR)

    sessions = [f for f in files if f.startswith("session_")]

    if not sessions:
        print("No sessions found.")
        return []

    print("\n📂 Available Sessions:")
    for i, s in enumerate(sessions):
        print(f"{i+1}. {s}")

    return sessions


def load_session(index):
    sessions = list_sessions()
    if not sessions:
        return None

    try:
        selected = sessions[index - 1]
        return f"{DATA_DIR}/{selected}"
    except:
        print("Invalid selection.")
        return None


def delete_session(index):
    sessions = list_sessions()
    if not sessions:
        return

    try:
        file_to_delete = f"{DATA_DIR}/{sessions[index - 1]}"
        os.remove(file_to_delete)
        print("🗑️ Session deleted.")
    except:
        print("Invalid selection.")