# backend/main.py
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import ValidationError
from schemas import Package, PredictResponse
from database import packaging_collection
from utils import estimate_saved_co2
import joblib

MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "rf_model.pkl")

app = FastAPI(title="SmartPack AI", version="0.1.0")

# CORS (allow local React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model (nice error if missing/corrupt)
def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model file not found. Run: `python backend/train_model.py` from project root."
        )
    try:
        return joblib.load(MODEL_PATH)
    except Exception as e:
        raise RuntimeError(f"Failed to load model: {e}")

model = None
try:
    model = load_model()
except Exception as e:
    # Start without model; /predict will raise helpful message
    print("⚠️  Model not loaded:", e)

@app.get("/")
def root():
    return {"status": "ok", "service": "SmartPack AI"}

@app.post("/predict", response_model=PredictResponse)
def predict_package(payload: Package):
    if model is None:
        raise HTTPException(
            status_code=500,
            detail="Model not loaded. Please run `python backend/train_model.py` then restart the server.",
        )

    # prepare features
    features = [[payload.length, payload.width, payload.height, payload.weight]]
    pred = model.predict(features)[0]
    saved_co2 = estimate_saved_co2(payload.length, payload.width, payload.height)

    # store in Mongo
    doc = {
        "length": payload.length,
        "width": payload.width,
        "height": payload.height,
        "weight": payload.weight,
        "optimized_box": pred,
        "saved_co2": saved_co2,
    }
    packaging_collection.insert_one(doc)

    return {"optimized_box": pred, "saved_co2": saved_co2}

@app.get("/history")
def history():
    items = list(packaging_collection.find({}, {"_id": 0}).sort("_id", -1))
    return items
