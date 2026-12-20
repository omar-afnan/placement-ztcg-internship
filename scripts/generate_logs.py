
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Reproducible synthetic data
random.seed(42)

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = PROJECT_ROOT / "logs"
OUTPUT_FILE = LOG_DIR / "synthetic_auth_logs.jsonl"

# Synthetic users and IP addresses
USERS = ["alice", "bob", "charlie", "admin", "guest"]

IP_ADDRESSES = [
    "192.0.2.10",
    "192.0.2.20",
    "198.51.100.15",
    "203.0.113.25",
]

API_ENDPOINTS = [
    "/api/login",
    "/api/profile",
    "/api/users",
    "/api/orders",
    "/api/dashboard",
]

def generate_event(timestamp):
    event_type = random.choices(
        ["normal", "auth_failure", "idor_probe"],
        weights=[70, 20, 10],
        k=1
    )[0]

    user = random.choice(USERS)
    ip = random.choice(IP_ADDRESSES)

    if event_type == "normal":
        return {
            "timestamp": timestamp.isoformat(),
            "event_type": "api_request",
            "username": user,
            "source_ip": ip,
            "endpoint": random.choice(API_ENDPOINTS),
            "status_code": 200,
            "severity": "low"
        }

    elif event_type == "auth_failure":
        return {
            "timestamp": timestamp.isoformat(),
            "event_type": "authentication_failure",
            "username": user,
            "source_ip": ip,
            "endpoint": "/api/login",
            "status_code": 401,
            "severity": "medium"
        }

    else:
        return {
            "timestamp": timestamp.isoformat(),
            "event_type": "idor_probe",
            "username": user,
            "source_ip": ip,
            "endpoint": "/api/users/other-user-id",
            "status_code": 403,
            "severity": "high"
        }


def generate_logs(total_events=100):
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    start_time = datetime.now(timezone.utc)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for i in range(total_events):
            timestamp = start_time + timedelta(seconds=i * 30)

            event = generate_event(timestamp)

            file.write(json.dumps(event) + "\n")

    print(f"Generated {total_events} synthetic security events.")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_logs()
