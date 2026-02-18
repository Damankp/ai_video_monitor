from datetime import datetime

events = []

def add_event(summary: str):
    # avoid duplicate entries
    if events and events[-1]["content"] == summary:
        return

    events.append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "role": "assistant",
        "content": summary
    })

def get_events():
    return events

def get_recent_summaries(limit=10):
    return [e["content"] for e in events[-limit:]]