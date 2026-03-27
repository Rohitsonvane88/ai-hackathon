#!/usr/bin/env python3
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

# Get existing events
print("Fetching existing events...")
try:
    response = requests.get(f"{BASE_URL}/api/v1/scheduler/events?year=2026&month=3")
    events = response.json()
    print(json.dumps(events, indent=2))
    
    if events.get("events") and len(events["events"]) > 0:
        # Get first event
        first_event = events["events"][0]
        event_id = first_event["id"]
        
        print(f"\n\nUpdating event: {event_id}")
        print(f"Original: {first_event}")
        
        # Update the event
        update_data = {
            "id": event_id,
            "equipment": first_event["equipment"],
            "day": 15,  # Change day to 15
            "time": "14:00",  # Change time
            "durationMins": 120  # Change duration
        }
        
        response = requests.put(
            f"{BASE_URL}/api/v1/scheduler/events/{event_id}?year=2026&month=3",
            json=update_data
        )
        
        print(f"\nUpdate response: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
        
except requests.exceptions.ConnectionError:
    print("ERROR: Could not connect to backend. Make sure the server is running on port 8000")
except Exception as e:
    print(f"ERROR: {e}")
