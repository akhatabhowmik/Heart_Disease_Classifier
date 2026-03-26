from pydantic import BaseModel, Field
from typing import Literal, Annotated
import pandas as pd

# Pydantic model to validate incoming data
class PatientInput(BaseModel):
    age: Annotated[int, Field(..., ge=0, le=120, description="Age of the Patient")]
    sex: Annotated[Literal["male", "female"], Field(..., description="Gender of the patient")]
    chest_pain_type: Annotated[Literal["ATA", "NAP", "ASY", "TA"], Field(..., description="Chest Pain Type of the Patient")]
    resting_bp: Annotated[int, Field(..., ge=0, le=300, description="Resting Blood Pressure of the Patient")]
    cholesterol: Annotated[int, Field(..., ge=0, le=600, description="Cholesterol of the Patient")]
    fasting_bs: Annotated[int, Field(..., ge=0, le=1, description="Fasting Blood Sugar of the Patient (1 if > 120 mg/dl, else 0)")]
    resting_ecg: Annotated[Literal["Normal", "LVH", "ST"], Field(..., description="Resting ECG of the Patient")]
    max_hr: Annotated[int, Field(..., ge=0, le=250, description="Max Heart Rate of the Patient")]
    exercise_angina: Annotated[Literal["Y", "N"], Field(..., description="Does the Patient have Exercise Induced Angina? (Y/N)")]
    oldpeak: Annotated[float, Field(..., ge=-10, le=10, description="ST Depression induced by Exercise")]
    slope: Annotated[Literal["Flat", "Up", "Down"], Field(..., description="Slope of the ST Segment")]


def preprocess(patient: PatientInput) -> pd.DataFrame:
   
    sex_map = {"female": 0, "male": 1}
    chest_pain_map = {"ASY": 0, "ATA": 1, "NAP": 2, "TA": 3}
    resting_ecg_map = {"LVH": 0, "Normal": 1, "ST": 2}
    exercise_angina_map = {"N": 0, "Y": 1}
    slope_map = {"Down": 0, "Flat": 1, "Up": 2}

    data = {
        "Age": [patient.age],
        "Sex": [sex_map[patient.sex]],
        "ChestPainType": [chest_pain_map[patient.chest_pain_type]],
        "RestingBP": [patient.resting_bp],
        "Cholesterol": [patient.cholesterol],
        "FastingBS": [patient.fasting_bs],
        "RestingECG": [resting_ecg_map[patient.resting_ecg]],
        "MaxHR": [patient.max_hr],
        "ExerciseAngina": [exercise_angina_map[patient.exercise_angina]],
        "Oldpeak": [patient.oldpeak],
        "ST_Slope": [slope_map[patient.slope]],
    }

    
    return pd.DataFrame(data).values

