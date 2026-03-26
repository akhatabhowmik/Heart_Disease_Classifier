import pickle
import pandas as pd
from schema.user_input import PatientInput, preprocess

# Load the trained model
MODEL_PATH = "model/random_forest_model.pkl"
MODEL_VERSION = '1.0.0'

try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
except FileNotFoundError:
    model = None
    print(f"Warning: Model file not found at {MODEL_PATH}")

def get_prediction(patient: PatientInput):
    """
    Takes patient input, preprocesses it, and returns the prediction, 
    result string, and confidence score.
    """
    if model is None:
        return None, "Model not loaded", 0.0
    
    arr = preprocess(patient)
    prediction = int(model.predict(arr)[0])
    
    # Get probabilities
    probabilities = model.predict_proba(arr)[0]
    confidence = float(probabilities[prediction])
    
    result = "Heart Disease" if prediction == 1 else "No Heart Disease"
    
    return prediction, result, confidence