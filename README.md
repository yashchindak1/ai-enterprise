# IBM AI Enterprise Workflow – Capstone Project

## Overview
This project demonstrates an end-to-end AI enterprise workflow including data ingestion, model development, API deployment, testing, logging, monitoring, and containerization.

---

## Unit Testing
- Unit tests are provided for:
  - API endpoints
  - Machine learning models
  - Logging functionality
- All unit tests can be executed using a single script: `run_tests.sh`

---

## API Functionality
- The API exposes a `/predict` endpoint.
- It supports predictions for:
  - Individual countries via query parameter
  - Aggregated predictions for all countries

---

## Models
- A baseline model and an improved model were implemented.
- Both models were evaluated and compared.

---

## Monitoring & Logging
- Prediction latency is logged for performance monitoring.
- Application logs are written to a dedicated log file.

---

## Data Ingestion
- Data ingestion is implemented as a reusable script (`ingest.py`) to facilitate automation.

---

## Isolation of Tests
- All unit tests are isolated from production models and logs and are contained within the `tests/` directory.

---

## Exploratory Data Analysis
- Visualizations were used during EDA to understand trends and compare baseline and improved models.

---

## Containerization
- The entire application is containerized using Docker.
- The provided Dockerfile builds and runs the application successfully.

---

## Conclusion
This project follows enterprise AI best practices including automation, testing, monitoring, and containerization.
