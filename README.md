# Real-Time ML Model Performance Degradation Prediction

## Project Overview
This project monitors machine learning model performance and predicts potential performance degradation using historical evaluation metrics.

## Objectives
- Track model performance across time windows.
- Analyze changes in accuracy, precision, recall, F1-score, and ROC-AUC.
- Predict potential model degradation.
- Expose monitoring results through a FastAPI REST API.

## Tech Stack
- Python
- Pandas and NumPy
- Scikit-learn
- FastAPI
- Pytest
- Git

## Key Features
- Data analysis and preprocessing
- Baseline model evaluation
- Degradation dataset and label generation
- Degradation prediction model
- Feature importance analysis
- REST API endpoints
- Automated tests

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/api/v1/status` | API status |
| GET | `/api/v1/degradation/metrics` | Model metrics |
| GET | `/api/v1/degradation/predict` | Predict potential degradation |

## Run the API
From the project root, activate your Python environment and run:

```powershell
python -m uvicorn backend.app.main:app --reload