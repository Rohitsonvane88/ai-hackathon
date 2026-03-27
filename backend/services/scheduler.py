import pandas as pd
from datetime import datetime, timedelta

# -------------------------------

# CALCULATE PRIORITY SCORE

# -------------------------------

def calculate_priority(row):
    try:
        return (
            0.5 * row.get("failure_prob", 0) +
            0.3 * (row.get("process_temp", 0) / 315) +
            0.2 * (row.get("torque", 0) / 80)
        )
    except Exception:
        return 0.5

# -------------------------------

# GENERATE SCHEDULE

# -------------------------------

def generate_schedule(df: pd.DataFrame):
    df = df.copy()

    # Ensure required columns exist
    required_cols = ["machine_id", "failure_prob"]
    for col in required_cols:
        if col not in df.columns:
            raise Exception(f"Missing column: {col}")

    # Calculate priority
    df["priority"] = df.apply(calculate_priority, axis=1)

    # Sort by priority (highest first)
    df = df.sort_values(by="priority", ascending=False)

    # Remove duplicates -> keep latest record per machine
    df = df.drop_duplicates(subset=["machine_id"], keep="last")

    # Assign schedule dates
    start_date = datetime.now()

    schedule = []
    for _, row in df.iterrows():
        scheduled_date = start_date + timedelta(days=len(schedule))

        schedule.append({
            "machine_id": int(row["machine_id"]),
            "title": f"Machine {int(row['machine_id'])} Maintenance",
            "priority": round(row["priority"], 3),
            "failure_prob": round(row["failure_prob"], 3),
            "scheduled_date": scheduled_date.strftime("%Y-%m-%d"),
            "status": "scheduled"
        })

    return pd.DataFrame(schedule)

# -------------------------------

# FORMAT FOR CALENDAR UI

# -------------------------------

def format_for_calendar(schedule_df: pd.DataFrame):
    events = []

    for _, row in schedule_df.iterrows():
        events.append({
            "title": row["title"],
            "date": row["scheduled_date"],
            "color": get_priority_color(row["priority"])
        })

    return events

# -------------------------------

# PRIORITY COLOR CODING

# -------------------------------

def get_priority_color(priority: float):
    if priority > 0.75:
        return "red"        # High risk
    elif priority > 0.5:
        return "orange"     # Medium risk
    else:
        return "green"      # Low risk
