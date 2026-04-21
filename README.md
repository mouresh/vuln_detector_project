AI-Powered Vulnerability Detection System

This project is an AI-driven web vulnerability scanner that combines machine learning using CodeBERT and static code analysis using Semgrep to automatically detect potential vulnerabilities in website code.


Features

FastAPI Web App – lightweight and high-performance backend

AI-based Vulnerability Detection – fine-tuned CodeBERT model

Static Analysis – Semgrep rule-based scanning

Modern UI – glassmorphism design with responsive dashboard

Detailed Results – color-coded risk levels (Low / Medium / High)


Folder Structure

vuln_detector_project/
│
├── app/
│   ├── main.py
│   ├── templates/
│   │   ├── index.html
│   │   └── result.html
│
├── fine_tuned_codebert/
│   ├── config.json
│   ├── pytorch_model.bin
│   ├── vocab.json
│   ├── merges.txt
│   ├── tokenizer_config.json
│   └── special_tokens_map.json
│
├── requirements.txt
└── README.md


How It Works

1. The user enters a website URL.

2. The application downloads HTML content.

3. Semgrep performs static code analysis on HTML/JavaScript.

4. CodeBERT analyzes extracted code snippets for vulnerabilities.

5. The system displays:

Semgrep findings

ML-based vulnerability probabilities


Prerequisites

Python 3.11 or higher

pip (Python package manager)

Git (optional)

Internet connection (for Semgrep rules)



Setup Instructions

1. Clone or Create the Project

git clone https://github.com/mouresh/vuln_detector_project.git
cd vuln_detector_project



2. Create a Virtual Environment

python -m venv venv

Activate:

Windows:


venv\Scripts\activate

Linux/macOS:


source venv/bin/activate


3. Install Dependencies

pip install -r requirements.txt


4. Add Model Files

Create a folder:

fine_tuned_codebert/

Add:

config.json

pytorch_model.bin

vocab.json

merges.txt

tokenizer_config.json

special_tokens_map.json


5. Run the Application

uvicorn app.main:app --reload

If needed:

python -m uvicorn app.main:app --reload


6. Open the Web App

Visit:

http://127.0.0.1:8000


Scanning Process

1. Enter a website URL (e.g., https://example.com)


2. Click "Start Scan"


3. The system performs:

Static analysis (Semgrep)

ML-based vulnerability detection (CodeBERT)


Results Overview

Component	Description

Semgrep Report	Displays static scan results
ML Predictions	Shows vulnerability probability
Risk Levels	Low / Medium / High


Example:

<script>eval(input)</script>   High Risk (92.4%)



Common Issues and Fixes

Problem	Solution

UnicodeEncodeError	Use UTF-8 encoding in main.py
ModuleNotFoundError: accelerate	pip install accelerate
Uvicorn not recognized	Use python -m uvicorn
Model not loading	Verify model files location
No Semgrep results	Update Semgrep



Technologies Used

FastAPI

Jinja2

Transformers

PyTorch

Semgrep

Requests


UI Overview

Home Page

Glassmorphism design

Gradient header

Input field for URL


Results Page

Dashboard layout

Risk indicators

Code snippets display

Option to scan another website


Example Flow

1. Run FastAPI


2. Open browser at http://127.0.0.1:8000


3. Enter URL


4. Start scan


5. View results

License

This project is licensed under the MIT License for educational and research use.

Author

Gandhodi Mouresh
B.Tech CSE (Cybersecurity) — MITS

