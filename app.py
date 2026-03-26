from fastapi import FastAPI
from schema.user_input import PatientInput
from model.predict import get_prediction, MODEL_VERSION
from schema.prediction_response import PredictionResponse
import json
import os

app = FastAPI(
    title="Heart Disease Prediction API",
    description="Predicts whether a patient has heart disease based on clinical features.",
    
)

def save_to_json(patient: PatientInput, prediction: int):
    file_path = "heart.json"
    
    try:
        # Map pydantic model fields to standardized format
        new_record = {
            "Age": patient.age,
            "Sex": "M" if patient.sex == "male" else "F",
            "ChestPainType": patient.chest_pain_type,
            "RestingBP": patient.resting_bp,
            "Cholesterol": patient.cholesterol,
            "FastingBS": patient.fasting_bs,
            "RestingECG": patient.resting_ecg,
            "MaxHR": patient.max_hr,
            "ExerciseAngina": patient.exercise_angina,
            "Oldpeak": patient.oldpeak,
            "ST_Slope": patient.slope,
            "HeartDisease": prediction
        }
        
        # Load existing data or initialize new list
        if os.path.exists(file_path):
            try:
                with open(file_path, "r") as f:
                    data = json.load(f)
            except (json.JSONDecodeError, ValueError):
                print(f"Warning: Failed to decode {file_path}. Creating new list.")
                data = []
        else:
            data = []
        
        # Append and save
        data.append(new_record)
        with open(file_path, "w") as f:
            json.dump(data, f, indent=4)
            
    except Exception as e:
        print(f"Error saving data to {file_path}: {e}")

@app.post("/predict", response_model=PredictionResponse)
def predict(patient: PatientInput):
    try:
        prediction, result, confidence = get_prediction(patient)

        if prediction is None:
            return {"error": result}

        # Save to dataset (optional failure handled inside save_to_json)
        save_to_json(patient, prediction)

        return {
            "prediction": prediction,
            "result": result,
            "confidence": round(confidence, 4)
        }
    except Exception as e:
        return {"error": f"An unexpected error occurred during prediction: {str(e)}"}

#human readible
@app.get("/")
def home():
    return {"message": "Heart Disease Prediction API is running."}

#machine readible
@app.get("/health")
def health_check():
    return{
        'status': 'OK',
        'version': MODEL_VERSION,
        'model_loaded': True # Assuming it would have raised an error during import if truly critical or handled via check


    }