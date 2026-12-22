# Intelligent Cyber Risk Management and Control Framework

A beginner-friendly Flask and MySQL prototype inspired by the supplied project report.

## Features
- Dashboard with risk and threat summary
- Risk assessment using likelihood x impact scoring
- Threat record management and status updates
- Employee cybersecurity training records
- Compliance and audit control records

## Requirements
- Python 3.10 or newer
- MySQL Server
- A web browser

## Setup
1. Install Python and MySQL Server.
2. Open this folder in CMD.
3. Create and activate a virtual environment (optional but recommended):
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install packages:
   ```cmd
   pip install -r requirements.txt
   ```
5. Open `database.py` and replace `YOUR_MYSQL_PASSWORD` with your MySQL root password.
6. Run:
   ```cmd
   python app.py
   ```
7. Open `http://127.0.0.1:5000` in your browser.

The application creates the `cyber_risk_management` database and its tables on first run.

## Important scope note
This is a working educational prototype. Threats are entered manually; it does not connect to live threat feeds or inspect live network traffic. Risk scores use a transparent rule-based calculation, not a trained machine-learning model. Do not use it as a production security platform.
