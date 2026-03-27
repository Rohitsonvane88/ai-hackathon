#!/usr/bin/env python3
import requests
import json
from datetime import date, timedelta

BASE_URL = "http://127.0.0.1:8000"

# Get today's date information
today = date.today()
print(f"Today's date: {today}")

# Test 1: Try to add event to a PAST date (should fail)
print("\n\n=== TEST 1: Try to add event to past date (should fail) ===")
past_date = today - timedelta(days=5)
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/scheduler/events/bulk",
        json={
            "year": past_date.year,
            "month": past_date.month,
            "items": [{
                "equipment": "Test-01",
                "day": past_date.day,
                "time": "10:00",
                "priority": "HIGH"
            }]
        }
    )
    print(f"Response: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"ERROR: {e}")

# Test 2: Try to add event to FUTURE date (should succeed)
print("\n\n=== TEST 2: Add event to future date (should succeed) ===")
future_date = today + timedelta(days=10)
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/scheduler/events/bulk",
        json={
            "year": future_date.year,
            "month": future_date.month,
            "items": [{
                "equipment": "Test-02",
                "day": future_date.day,
                "time": "14:00",
                "priority": "MEDIUM"
            }]
        }
    )
    print(f"Response: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"ERROR: {e}")

# Test 3: Try to update existing event to a PAST date (should fail)
print("\n\n=== TEST 3: Try to update event to past date (should fail) ===")
try:
    # First get count of existing events
    response = requests.get(f"{BASE_URL}/api/v1/scheduler/events?year=2026&month=3")
    events = response.json()
    if events.get("events"):
        first_event = events["events"][0]
        event_id = first_event["id"]
        
        # Try to update to past date
        response = requests.put(
            f"{BASE_URL}/api/v1/scheduler/events/{event_id}?year=2026&month=3",
            json={
                "id": event_id,
                "equipment": first_event["equipment"],
                "day": 10,  # Past date (today is 27)
                "time": "10:00",
                "durationMins": 90
            }
        )
        print(f"Response: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"ERROR: {e}")

# Test 4: Try to update existing event to FUTURE date (should succeed)
print("\n\n=== TEST 4: Update event to future date (should succeed) ===")
try:
    response = requests.get(f"{BASE_URL}/api/v1/scheduler/events?year=2026&month=4")
    events = response.json()
    if events.get("events"):
        first_event = events["events"][0]
        event_id = first_event["id"]
        
        # Update to future date in April
        response = requests.put(
            f"{BASE_URL}/api/v1/scheduler/events/{event_id}?year=2026&month=4",
            json={
                "id": event_id,
                "equipment": first_event["equipment"],
                "day": 15,  # Future date in April
                "time": "14:00",
                "durationMins": 120
            }
        )
        print(f"Response: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"ERROR: {e}")

print("\n\nTesting complete!")
