# Foundational DevOps CI/CD Workflow with Git & Jenkins

## Overview
This repository implements an end-to-end DevOps workflow featuring Git version control, a reproducible declarative `Jenkinsfile`, automated `pytest` verification, and automated artifact deployment.

## Pipeline Architecture
1. **Source Checkout:** Pulls the latest commit from GitHub.
2. **Build & Dependencies:** Creates an isolated Python virtual environment and installs `Flask` and `pytest`.
3. **Continuous Integration (Test):** Executes automated unit and endpoint tests (`pytest`).
4. **Automated Deployment:** Packages the verified application into the release directory and logs the build metadata.

## How to Run Locally
```bash
pip install -r requirements.txt
PYTHONPATH=. pytest -v
python app/main.py