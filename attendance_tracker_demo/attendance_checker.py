
import csv
import json
import os
from datetime import datetime

HELPERS_DIR = "Helpers"
REPORTS_DIR = "reports"
CONFIG_FILE = os.path.join(HELPERS_DIR, "config.json")
ASSETS_FILE = os.path.join(HELPERS_DIR, "assets.csv")
REPORT_LOG = os.path.join(REPORTS_DIR, "reports.log")


def load_config():
    with open(CONFIG_FILE) as f:
        return json.load(f)


def load_assets():
    with open(ASSETS_FILE) as f:
        reader = csv.DictReader(f)
        return [row for row in reader]


def calculate_attendance(asset, total_sessions):
    attended = int(asset["Attendance Count"])
    return (attended / total_sessions) * 100


def log_alert(message):
    os.makedirs(REPORTS_DIR, exist_ok=True)
    with open(REPORT_LOG, "a") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}\n")


def run_attendance_check():
    config = load_config()
    assets = load_assets()
    thresholds = config.get("thresholds", {"warning": 75, "failure": 50})
    total_sessions = config.get("total_sessions", 15)
    run_mode = config.get("run_mode", "live")

    log_alert(f"--- Attendance Report Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---")

    for asset in assets:
        attendance_percent = calculate_attendance(asset, total_sessions)
        email = asset["Email"]
        name = asset["Names"]

        if attendance_percent < thresholds["failure"]:
            message = f"URGENT: {name}, your attendance is {attendance_percent:.1f}%. You will fail this class."
        elif attendance_percent < thresholds["warning"]:
            message = f"WARNING: {name}, your attendance is {attendance_percent:.1f}%. Please improve."
        else:
            message = f"OK: {name}, your attendance is {attendance_percent:.1f}%."

        if run_mode == "live":
            log_alert(f"ALERT SENT TO {email}: {message}")
        else:
            print(message)


if __name__ == "__main__":
    run_attendance_check()

