# backend/utils.py
def estimate_saved_co2(length: float, width: float, height: float) -> float:
    # toy calc: proportional to reduced volume (dummy for demo)
    return round((length * width * height) * 0.0005, 3)
