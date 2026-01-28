import datetime

def log_event(event):
    timestamp = datetime.datetime.utcnow().isoformat()
    print(f"[{timestamp}] {event}")