# 🎼 S09: The Conductor
### Automated System Auditor & Threat Reporter

## 🛡️ Mission Objective
This project automates the weekly process audit for a Linux environment. It uses Python to interface with the OS, identify unauthorized processes (specifically cryptominers), and generate a machine-readable security alert.

## ⚙️ Technologies Used
* **Python 3**: The core automation engine.
* **Subprocess Module**: Used to execute and capture Linux shell commands (`ps aux`).
* **JSON Library**: Used to format security alerts for SIEM integration.
* **Linux (Ubuntu)**: The target operating system for the audit.

## 🚀 How It Works
1. The script runs `ps aux` to capture all active system processes.
2. It interrogates the output for a specific threat signature (`unauthorized_cryptominer`).
3. If detected, it generates a `security_alert.json` file with a "High" severity rating.

## 📂 Artifacts
* `system_auditor.py`: The main automation script.
* `security_alert.json`: The generated forensic evidence.
