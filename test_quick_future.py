#!/usr/bin/env python3
import requests
import json
from datetime import date
import time

BASE_URL = "http://127.0.0.1:8000"

today = date.today()
if today.month == 12:
    future_month = 1
    future_year = today.year + 1
else:
    future_month = today.month + 1
    future_year = today.year

print("=" * 70)
print("RECOMMENDATIONS ONE MONTH FUTURE - QUICK TEST")
print("=" * 70)

print(f"\nToday: {today.strftime('%B %d, %Y')}")
print(f"Expected future month for recommendations: {future_year}-{future_month:02d}")

# Test 1: Greeting (no recommendations)
print("\n" + "=" * 70)
print("TEST 1: Greeting (should have no recommendations)")
print("=" * 70)
try:
    start = time.time()
    print("Sending request...")
    response = requests.post(
        f"{BASE_URL}/chat",
        json={
            "query": "hello",
            "selectedEquipment": [],
            "year": 2026,
            "month": 3,
            "weekStartDay": 23
        },
        timeout=30
    )
    elapsed = time.time() - start
    
    if response.status_code == 200:
        payload = response.json()
        recs = payload.get('recommendations', [])
        print(f"✓ Status: {response.status_code}, Time: {elapsed:.2f}s")
        print(f"✓ Recommendations: {len(recs)}")
    else:
        print(f"✗ Status: {response.status_code}")
except Exception as e:
    print(f"✗ ERROR: {e}")

# Test 2: Scheduling request (should have recommendations)
print("\n" + "=" * 70)
print("TEST 2: Schedule request (should have recommendations for future month)")
print("=" * 70)
try:
    start = time.time()
    print("Sending request...")
    response = requests.post(
        f"{BASE_URL}/chat",
        json={
            "query": "schedule maintenance",
            "selectedEquipment": ["Pump-02"],
            "year": 2026,
            "month": 3,
            "weekStartDay": 23
        },
        timeout=30
    )
    elapsed = time.time() - start
    
    if response.status_code == 200:
        payload = response.json()
        recs = payload.get('recommendations', [])
        print(f"✓ Status: {response.status_code}, Time: {elapsed:.2f}s")
        if recs:
            print(f"✓ Got {len(recs)} recommendations:")
            for rec in recs:
                print(f"  - {rec['equipment']}: day {rec['day']}, {rec['time']} ({rec['priority']})")
                if rec['day'] >= today.day - 2 and rec['day'] <= today.day + 2:
                    print(f"    ✓ Day is around {today.day} (as expected for {future_year}-{future_month:02d})")
        else:
            print("✗ No recommendations returned")
    else:
        print(f"✗ Status: {response.status_code}")
        print(f"Response: {response.text[:200]}")
except Exception as e:
    print(f"✗ ERROR: {e}")

print("\n" + "=" * 70)
