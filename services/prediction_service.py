import pandas as pd
from models.ml_model import model  # your loaded model

def predict_insurance(data: dict):
    """
    Accepts a dict with keys:
    'bmi', 'age_group', 'lifestyle_risk', 'city_tier', 'income_lpa', 'occupation'
    Returns prediction along with probabilities if available.
    """
    # Convert dict to dataframe for prediction
    df = pd.DataFrame([data])

    # Make prediction
    pred = model.predict(df)[0]

    # Get probabilities if model supports it
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(df)[0]
        class_probs = dict(zip(model.classes_, probs.round(2)))
        confidence = max(probs)
    else:
        class_probs = {pred: 1.0}  # fallback if predict_proba is not available
        confidence = 1.0

    return {
        "predicted_category": pred,
        "class_probabilities": class_probs,
        "confidence": confidence
    }
