# backend/train_model.py
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "dataset", "sample_data.csv")
MODEL_DIR = os.path.join(os.path.dirname(__file__), "models")
MODEL_PATH = os.path.join(MODEL_DIR, "rf_model.pkl")

def ensure_sample_data():
    if not os.path.exists(DATA_PATH):
        os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
        with open(DATA_PATH, "w", encoding="utf-8") as f:
            f.write(
                "length,width,height,weight,optimized_box\n"
                "10,5,4,2,Small_Box\n"
                "12,6,5,3,Small_Box\n"
                "20,10,15,5,Medium_Box\n"
                "25,12,18,7,Medium_Box\n"
                "50,30,40,20,Large_Box\n"
                "55,35,45,25,Large_Box\n"
            )

def train():
    ensure_sample_data()
    df = pd.read_csv(DATA_PATH)
    X = df[["length", "width", "height", "weight"]]
    y = df["optimized_box"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=120, random_state=42)
    model.fit(X_train, y_train)

    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"✅ Model saved to {MODEL_PATH}")

if __name__ == "__main__":
    train()
