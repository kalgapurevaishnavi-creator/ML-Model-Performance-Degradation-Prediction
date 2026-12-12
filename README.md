# Real-Time ML Model Performance Degradation Prediction

## Project Overview

This project monitors machine learning model performance over time and predicts potential performance degradation using historical evaluation metrics.

It provides a FastAPI backend and a React-based frontend dashboard for monitoring model health, performance, and data drift.

## Objectives

- Monitor model performance across different time windows.
- Track Accuracy, Precision, Recall, F1-score, and ROC-AUC.
- Detect potential data drift.
- Predict potential model performance degradation.
- Display monitoring results through a web dashboard and REST API.

## Tech Stack

- Python
- Pandas and NumPy
- Scikit-learn
- FastAPI
- React.js
- Vite
- JavaScript
- Recharts
- Pytest
- Git

## Key Features

- Data understanding and preprocessing
- Exploratory Data Analysis (EDA)
- Baseline model training and evaluation
- Historical performance monitoring
- Data drift analysis
- Degradation dataset and label generation
- Degradation prediction
- Model health monitoring
- Feature importance analysis
- REST API integration
- Automated testing
- Interactive monitoring dashboard

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Backend health check |
| GET | `/api/v1/status` | API status |
| GET | `/api/v1/health/` | Model health |
| GET | `/api/v1/monitoring/` | Performance history |
| GET | `/api/v1/drift/` | Data drift report |
| GET | `/api/v1/degradation/metrics` | Degradation model metrics |
| GET | `/api/v1/degradation/predict` | Degradation prediction |
| GET | `/api/v1/models/` | Model evaluation metrics |
| GET | `/api/v1/predictions/` | Prediction result |

## Run the Backend

From the project root, activate your Python environment and run:

```powershell
python -m uvicorn backend.app.main:app --reload