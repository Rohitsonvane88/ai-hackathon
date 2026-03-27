import pandas as pd
from datetime import datetime

# -------------------------------

# LOAD DATA

# -------------------------------

def load_csv(path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(path)
    except Exception as e:
        raise Exception(f"Error loading CSV: {str(e)}")

# -------------------------------

# RISK SCORE CALCULATION

# -------------------------------

def calculate_risk_score(row):
    try:
        return (
            0.25 * row.get("process_temp", 0) / 315 +
            0.25 * row.get("rpm", 0) / 3000 +
            0.25 * row.get("torque", 0) / 80 +
            0.25 * row.get("Tool wear [min]", 0) / 250
        )
    except Exception:
        return 0.5  # fallback

# -------------------------------

# ENRICH QUERY FOR RAG

# -------------------------------

def enrich_query(query: str, machine_data: dict = None) -> str:
    if not machine_data:
        return query

    context = f"""
Machine Context:
Machine ID: {machine_data.get('machine_id')}
Temperature: {machine_data.get('process_temp')}
RPM: {machine_data.get('rpm')}
Torque: {machine_data.get('torque')}
Tool Wear: {machine_data.get('Tool wear [min]')}
Risk Score: {machine_data.get('risk_score')}
"""

    return context + "\nUser Question: " + query

# -------------------------------

# TIMESTAMP UTILS

# -------------------------------

def get_current_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# -------------------------------

# VALIDATE MACHINE DATA

# -------------------------------

def validate_machine_data(df: pd.DataFrame):
    required_cols = [
        "machine_id",
        "process_temp",
        "rpm",
        "torque",
        "Tool wear [min]"
    ]

    missing = [col for col in required_cols if col not in df.columns]

    if missing:
        raise Exception(f"Missing required columns: {missing}")

    return True
