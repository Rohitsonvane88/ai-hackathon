#!/usr/bin/env python3
from datetime import date
import calendar

def _get_future_month_date():
    """Get the date one month in the future."""
    today = date.today()
    
    # Calculate next month
    if today.month == 12:
        next_year = today.year + 1
        next_month = 1
    else:
        next_year = today.year
        next_month = today.month + 1
    
    # Handle day overflow (e.g., Jan 31 + 1 month = Feb 28/29)
    days_in_next_month = calendar.monthrange(next_year, next_month)[1]
    next_day = min(today.day, days_in_next_month)
    
    return next_year, next_month, next_day

# Test the function
print("Testing _get_future_month_date()...")
today = date.today()
print(f"Today: {today}")

result = _get_future_month_date()
print(f"Future month date: {result}")
print(f"  Year: {result[0]}")
print(f"  Month: {result[1]}")
print(f"  Day: {result[2]}")

# Verify it's actually one month ahead
expected_year = today.year if today.month != 12 else today.year + 1
expected_month = (today.month % 12) + 1
expected_day = min(today.day, calendar.monthrange(expected_year, expected_month)[1])

print(f"\nExpected: ({expected_year}, {expected_month}, {expected_day})")
print(f"Got:      ({result[0]}, {result[1]}, {result[2]})")

if result == (expected_year, expected_month, expected_day):
    print("✓ PASS: Function works correctly")
else:
    print("✗ FAIL: Function returned unexpected result")
