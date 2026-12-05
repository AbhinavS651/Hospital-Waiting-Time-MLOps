
import pandas as pd

def preprocess_data(df):

    df = df.copy()

    df = df.drop_duplicates()

    required_columns = [
        "Patients_In_Queue",
        "Doctors_Available",
        "Nurses_Available",
        "Arrival_Rate",
        "Patients_In_Service",
        "Average_Consultation_Time",
        "Emergency_Patients",
        "Outbreak_Level"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Input contains missing values")

    numeric_columns = [
        "Patients_In_Queue",
        "Doctors_Available",
        "Nurses_Available",
        "Arrival_Rate",
        "Patients_In_Service",
        "Average_Consultation_Time",
        "Emergency_Patients"
    ]

    if (df[numeric_columns] < 0).any().any():
        raise ValueError("Values cannot be negative")

    if (df["Doctors_Available"] < 1).any():
        raise ValueError("At least one doctor must be available")

    if not df["Outbreak_Level"].isin([0, 1]).all():
        raise ValueError("Outbreak_Level must be 0 or 1")

    return df


def engineer_features(df):

    df = df.copy()

    df["Doctor_Load"] = (
        df["Patients_In_Queue"] /
        df["Doctors_Available"]
    )

    df["Queue_Congestion"] = (
        df["Patients_In_Queue"] +
        df["Arrival_Rate"]
    )

    df["Staff_Availability"] = (
        df["Doctors_Available"] +
        df["Nurses_Available"]
    )

    return df
