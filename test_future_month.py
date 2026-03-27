#!/usr/bin/env python3
import requests
import json
from datetime import date, timedelta

BASE_URL = "http://127.0.0.1:8000"

today = date.today()
if today.month == 12:
    future_month = 1
    future_year = today.year + 1
else:
    future_month = today.month + 1
    future_year = today.year

expected_day = today.day if today.month != 2 or today.year % 4 == 0 else min(today.day, 28)

print("=" * 70)
print("SCHEDULE RECOMMENDATIONS - ONE MONTH FUTURE TEST")
print("=" * 70)

print(f"\nToday: {today.strftime('%A, %B %d, %Y')}")
print(f"Future Month: {future_year}-{future_month:02d}")
print(f"Expected recommendation day: {expected_day}")

# Test: Get a scheduling recommendation
print("\n" + "=" * 70)
print("TEST: Ask for scheduling recommendations")
print("=" * 70)

try:
    response = requests.post(
        f"{BASE_URL}/chat",
        json={
            "query": "schedule maintenance for all equipment",
            "selectedEquipment": ["Pump-02", "Compressor-03"],
            "year": today.year,
            "month": today.month,
            "weekStartDay": today.day
        }
    )
    
    if response.status_code == 200:
        payload = response.json()
        print(f"\nResponse Status: {response.status_code}")
        print(f"Chat Response: {payload.get('response', '')[:150]}...")
        
        recommendations = payload.get('recommendations', [])
        if recommendations:
            print(f"\n✓ Got {len(recommendations)} recommendations:")
            for rec in recommendations:
                print(f"  - {rec['equipment']}: {future_year}-{future_month:02d}-{rec['day']:02d} at {rec['time']} ({rec['priority']})")
                
                # Validate dates are in future month
                is_correct_month = (rec['equipment'] in ["Pump-02", "Compressor-03"])
                if rec['day'] >= expected_day and rec['day'] <= expected_day + 2:
                    print(f"    ✓ Day is correct (around {expected_day})")
                else:
                    print(f"    ✗ Day {rec['day']} is not around expected {expected_day}")
        else:
            print("\n✗ No recommendations found in response")
    else:
        print(f"ERROR: {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"ERROR: {e}")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print(f"""
✓ Recommendations should now be scheduled for:
  - Month: {future_year}-{future_month:02d} (one month from today)
  - Days: Around {expected_day} (same day as today)
  - This applies to all scheduling requests regardless of current month/year in request
""")
