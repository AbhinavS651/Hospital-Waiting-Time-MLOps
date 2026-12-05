
import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.preprocessing import (
    preprocess_data,
    engineer_features
)

app = FastAPI(
    title="Hospital Waiting Time Prediction API",
    description="Predicts outpatient waiting time in minutes",
    version="1.0"
)

# Load the trained model
model = joblib.load("models/production_model.pkl")

# Load the feature columns
features = joblib.load("models/feature_columns.pkl")


class PatientInput(BaseModel):

    Patients_In_Queue: int = Field(ge=0)
    Doctors_Available: int = Field(ge=1)
    Nurses_Available: int = Field(ge=0)
    Arrival_Rate: float = Field(ge=0)
    Patients_In_Service: int = Field(ge=0)
    Average_Consultation_Time: float = Field(ge=0)
    Emergency_Patients: int = Field(ge=0)
    Outbreak_Level: int = Field(ge=0, le=1)


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "message": "Hospital Waiting Time API is running"
    }


@app.post("/predict")
def predict_waiting_time(data: PatientInput):

    try:

        input_df = pd.DataFrame([data.model_dump()])

        clean_df = preprocess_data(input_df)

        engineered_df = engineer_features(clean_df)

        X = engineered_df[features]

        prediction = model.predict(X)[0]

        return {
            "predicted_waiting_time_minutes": round(
                float(prediction), 2
            ),
            "unit": "minutes"
        }

    except Exception as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
