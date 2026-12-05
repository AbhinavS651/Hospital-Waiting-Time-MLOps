
from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_prediction_endpoint():

    patient_data = {
        "Patients_In_Queue": 15,
        "Doctors_Available": 3,
        "Nurses_Available": 5,
        "Arrival_Rate": 10.5,
        "Patients_In_Service": 8,
        "Average_Consultation_Time": 15.0,
        "Emergency_Patients": 2,
        "Outbreak_Level": 0
    }

    response = client.post(
        "/predict",
        json=patient_data
    )

    assert response.status_code == 200

    result = response.json()

    assert "predicted_waiting_time_minutes" in result
    assert result["predicted_waiting_time_minutes"] >= 0


def test_invalid_input():

    patient_data = {
        "Patients_In_Queue": 15,
        "Doctors_Available": 0,
        "Nurses_Available": 5,
        "Arrival_Rate": 10.5,
        "Patients_In_Service": 8,
        "Average_Consultation_Time": 15.0,
        "Emergency_Patients": 2,
        "Outbreak_Level": 0
    }

    response = client.post(
        "/predict",
        json=patient_data
    )

    assert response.status_code == 422
