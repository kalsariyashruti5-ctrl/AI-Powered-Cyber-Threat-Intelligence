import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Dataset વાંચો
data = pd.read_csv("dataset.csv")

# Features અને Target અલગ કરો
X = data.drop("threat", axis=1)
y = data["threat"]

# AI Model બનાવો
model = RandomForestClassifier(random_state=42)

# Model Train કરો
model.fit(X, y)

# Model Save કરો
joblib.dump(model, "model.pkl")

print("✅ Model Saved Successfully!")