# backend/services/ml_model.py

import os
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.utils import resample

MODEL_PATH = "backend/models/trained_model.pkl"

# -------------------------------

# FEATURE ENGINEERING

# -------------------------------

def prepare_features(df: pd.DataFrame):
    df = df.copy()

    # Standardize column names
    df.columns = [str(col).strip() for col in df.columns]
    df.rename(columns={
        "Air temperature [K]": "air_temp",
        "Process temperature [K]": "process_temp",
        "Rotational speed [rpm]": "rpm",
        "Torque [Nm]": "torque",
        "Tool wear [min]": "tool_wear",
        "Target": "failure",
        "Machine failure": "failure"
    }, inplace=True)

    # Derived features
    df["temp_diff"] = df["process_temp"] - df["air_temp"]
    df["high_stress"] = (df["torque"] > 60).astype(int)

    features = [
        "air_temp",
        "process_temp",
        "rpm",
        "torque",
        "tool_wear",
        "temp_diff",
        "high_stress"
    ]

    missing_features = [col for col in features if col not in df.columns]
    if missing_features:
        raise ValueError(f"Missing required feature columns: {missing_features}")

    if "failure" not in df.columns:
        raise ValueError(
            "Missing target column. Expected one of: 'Target', 'Machine failure', or 'failure'."
        )

    # Fill missing values (safe fallback)
    df[features] = df[features].fillna(df[features].mean())

    return df[features], df["failure"]

# -------------------------------

# HANDLE CLASS IMBALANCE

# -------------------------------

def balance_data(X, y):
    df = X.copy()
    df["failure"] = y

    majority = df[df.failure == 0]
    minority = df[df.failure == 1]

    # If no failures exist, skip balancing
    if len(minority) == 0:
        return X, y

    minority_upsampled = resample(
        minority,
        replace=True,
        n_samples=len(majority),
        random_state=42
    )

    balanced_df = pd.concat([majority, minority_upsampled])

    return balanced_df.drop("failure", axis=1), balanced_df["failure"]

# -------------------------------

# TRAIN MODEL

# -------------------------------

def train_model(df: pd.DataFrame):
    X, y = prepare_features(df)

    # Balance dataset
    X_balanced, y_balanced = balance_data(X, y)

    X_train, X_test, y_train, y_test = train_test_split(
        X_balanced,
        y_balanced,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )

    model.fit(X_train, y_train)

    # Save model
    os.makedirs("backend/models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    return model

# -------------------------------

# LOAD MODEL

# -------------------------------

def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return None

# -------------------------------

# PREDICT FAILURE PROBABILITY

# -------------------------------

def predict_failure(df: pd.DataFrame):
    model = load_model()

    # Train if model not found
    if model is None:
        model = train_model(df)

    X, _ = prepare_features(df)

    # Return probability of failure (class 1)
    probs = model.predict_proba(X)[:, 1]

    return probs
