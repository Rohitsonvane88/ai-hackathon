import pandas as pd
from backend.services.ml_model import train_model

# Load dataset

df = pd.read_csv("backend/data/logs.csv")

# Train model (this will also save .pkl)

model = train_model(df)

print("✅ Model trained and saved successfully!")