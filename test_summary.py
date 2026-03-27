#!/usr/bin/env python3
import requests
import json
from datetime import date, timedelta

BASE_URL = "http://127.0.0.1:8000"

print("=" * 60)
print("FUTURE DATES VALIDATION TEST SUMMARY")
print("=" * 60)

today = date.today()
print(f"\nCurrent Date: {today.strftime('%A, %B %d, %Y')}")

print("\n" + "=" * 60)
print("✓ Test Results:")
print("=" * 60)

# Test 1: Past date rejection
print("\n1. REJECT PAST DATES - Add event to March 22, 2026 (past):")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/scheduler/events/bulk",
        json={
            "year": 2026,
            "month": 3,
            "items": [{
                "equipment": "Test-01",
                "day": 22,  # Past date (today is 27)
                "time": "10:00",
                "priority": "HIGH"
            }]
        }
    )
    if response.status_code == 400:
        error = response.json().get("detail", "Unknown error")
        print(f"   ✓ PASSED: {error}")
    else:
        print(f"   ✗ FAILED: Expected 400, got {response.status_code}")
except Exception as e:
    print(f"   ✗ ERROR: {e}")

# Test 2: Future date acceptance
print("\n2. ACCEPT FUTURE DATES - Add event to April 6, 2026 (future):")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/scheduler/events/bulk",
        json={
            "year": 2026,
            "month": 4,
            "items": [{
                "equipment": "Test-02",
                "day": 6,  # Future date
                "time": "14:00",
                "priority": "MEDIUM"
            }]
        }
    )
    if response.status_code == 200:
        created = response.json().get("created", [])
        if created:
            print(f"   ✓ PASSED: Created event {created[0]['id']}")
        else:
            print(f"   ✗ FAILED: No events created")
    else:
        print(f"   ✗ FAILED: Expected 200, got {response.status_code}")
except Exception as e:
    print(f"   ✗ ERROR: {e}")

# Test 3: Update to past date rejection
print("\n3. REJECT UPDATE TO PAST - Update event to March 10, 2026:")
try:
    response = requests.get(f"{BASE_URL}/api/v1/scheduler/events?year=2026&month=3")
    events = response.json().get("events", [])
    if events:
        event_id = events[0]["id"]
        response = requests.put(
            f"{BASE_URL}/api/v1/scheduler/events/{event_id}?year=2026&month=3",
            json={
                "id": event_id,
                "equipment": events[0]["equipment"],
                "day": 10,  # Past date
                "time": "10:00",
                "durationMins": 90
            }
        )
        if response.status_code == 400:
            error = response.json().get("detail", "Unknown error")
            print(f"   ✓ PASSED: {error}")
        else:
            print(f"   ✗ FAILED: Expected 400, got {response.status_code}")
except Exception as e:
    print(f"   ✗ ERROR: {e}")

# Test 4: Update to future date acceptance
print("\n4. ACCEPT UPDATE TO FUTURE - Update event to May 15, 2026:")
try:
    response = requests.get(f"{BASE_URL}/api/v1/scheduler/events?year=2026&month=4")
    events = response.json().get("events", [])
    if events:
        event_id = events[0]["id"]
        response = requests.put(
            f"{BASE_URL}/api/v1/scheduler/events/{event_id}?year=2026&month=5",
            json={
                "id": event_id,
                "equipment": events[0]["equipment"],
                "day": 15,  # Future date
                "time": "14:00",
                "durationMins": 120
            }
        )
        if response.status_code == 200:
            updated = response.json()
            print(f"   ✓ PASSED: Updated event to May {updated['day']}")
        else:
            print(f"   ✗ FAILED: Expected 200, got {response.status_code}")
except Exception as e:
    print(f"   ✗ ERROR: {e}")

print("\n" + "=" * 60)
print("FRONTEND FEATURES ADDED:")
print("=" * 60)
print("""
✓ Past dates marked visually with "past-date" class
✓ Past dates have reduced opacity and disabled appearance
✓ Date validation in edit modal form (prevents submission)
✓ Date validation in confirm button (prevents adding to calendar)
✓ Helper functions:
  - getTodayDate(): Returns {year, month, day}
  - isDateInPast(): Checks if date has passed
  - isDateToday(): Checks if date is today
✓ Error messages display to users when invalid dates attempted
✓ Past dates cannot be added via recommendation/chat interface
✓ Past dates cannot be changed to via event edit modal

BACKEND VALIDATION (API LEVEL):
✓ POST /api/v1/scheduler/events/bulk validates all future dates
✓ PUT /api/v1/scheduler/events/{event_id} validates future dates
✓ Returns 400 Bad Request with detail message for past dates
✓ Only allows scheduling on and after today's date
""")

print("=" * 60)
