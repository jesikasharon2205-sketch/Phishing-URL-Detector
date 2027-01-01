
# 🛡️ Phishing URL Detector

A beginner-friendly cybersecurity project that analyses website URLs and identifies potentially suspicious characteristics using Python and rule-based detection.

## 🚀 Project Overview

Phishing attacks use deceptive links to trick users into revealing sensitive information.

This project analyses URL patterns and assigns a risk indicator score based on suspicious characteristics.

## ✨ Features

- URL validation
- HTTPS verification
- Suspicious keyword detection
- IP address detection
- URL length analysis
- Multiple hyphen detection
- URL shortener detection
- Punycode domain detection
- Subdomain analysis
- URL credential detection
- Risk score calculation
- Visual risk meter
- Automated unit testing

## 🛠️ Technologies Used

- Python
- Flask
- HTML
- CSS
- Regular Expressions
- Python unittest

## 📂 Project Structure

```text
Phishing-URL-Detector/
│
├── app.py
├── detector.py
├── test_detector.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Phishing-URL-Detector
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5000

## 🧪 Run Automated Tests

```bash
python -m unittest -v test_detector.py
```

## 📊 Risk Classification

| Score | Classification |
|---|---|
| 0–24 | Low Risk |
| 25–49 | Suspicious |
| 50–100 | High Risk |

## ⚠️ Disclaimer

This project uses basic rule-based URL analysis for educational purposes.

It does not use a verified threat-intelligence database or guarantee that a website is safe or malicious.

A low-risk result does not mean a website is trustworthy. HTTPS alone does not guarantee legitimacy.

## 👩‍💻 Author

Jesika Sharon P A 

B.Tech Computer Science and Business Systems

Cybersecurity Learning Project
