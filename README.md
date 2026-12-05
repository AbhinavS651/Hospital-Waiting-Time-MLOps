# Hospital Outpatient Waiting Time Estimation – MLOps

## Project Overview

This project predicts the estimated waiting time (in minutes) for patients visiting a hospital outpatient department.

A machine learning model is developed using hospital-related information such as:
- Number of patients in queue
- Doctors and nurses available
- Patient arrival rate
- Patients currently in service
- Average consultation time
- Emergency patients
- Outbreak level

The project uses two dataset versions:
- **V1:** Routine hospital data.
- **V2:** Updated data containing routine and additional outbreak records.

The models are trained and evaluated to identify a suitable model for predicting waiting times under different hospital conditions.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- MLflow
- Prefect
- FastAPI
- Pytest
- GitHub Actions
- Joblib

## Project Workflow

1. Generated and maintained V1 and V2 datasets.
2. Performed data preprocessing and validation.
3. Created engineered features such as Doctor Load, Queue Congestion, and Staff Availability.
4. Trained a baseline Random Forest model using V1 data.
5. Retrained and tuned the model using V2 data.
6. Compared models using MAE, RMSE, and R².
7. Tracked and registered models using MLflow.
8. Automated preprocessing, training, evaluation, and model registration using Prefect.
9. Developed FastAPI endpoints for health checking and waiting-time prediction.
10. Tested API functionality and invalid inputs using Pytest.
11. Configured GitHub Actions for automated testing.

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Checks API availability |
| `/predict` | POST | Predicts patient waiting time |

## Model Evaluation

The models are evaluated using:

- **MAE:** Mean Absolute Error
- **RMSE:** Root Mean Squared Error
- **R²:** Coefficient of Determination

Evaluation is performed separately on routine records, outbreak records, and the combined held-out dataset.

The detailed results are available in `data/model_comparison.csv`.

## Testing Results

The API test cases were executed successfully:

- Health endpoint test – PASSED
- Prediction endpoint test – PASSED
- Invalid input test – PASSED

**Total: 3 tests passed.**

## Project Output

The final project provides:
- A trained hospital waiting-time prediction model.
- A reusable preprocessing and feature-engineering pipeline.
- MLflow model tracking and registration.
- An automated Prefect workflow.
- A FastAPI prediction service.
- Automated API testing through GitHub Actions.

## Repository Structure

```text
Hospital-Waiting-Time-MLOps/
│
├── data/
├── models/
├── src/
├── tests/
├── .github/
│   └── workflows/
│       └── ci.yml
├── requirements.txt
└── README.md
```

## Conclusion

This project demonstrates an end-to-end MLOps pipeline for hospital outpatient waiting-time estimation, covering dataset versioning, feature engineering, model training, experiment tracking, workflow automation, API deployment, and automated testing.
