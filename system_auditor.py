import subprocess
import json

# Instruction 1: Execute ps aux to see all running processes
process_list = subprocess.run(["ps", "aux"], capture_output=True, text=True)

# Instruction 2: Check for the specific unauthorized process
unauthorized_proc = "unauthorized_cryptominer"

if unauthorized_proc in process_list.stdout:
    print(f"🚨 THREAT DETECTED: {unauthorized_proc} is running!")

    # Instruction 3: Create the alert dictionary
    alert_data = {
        "event": "Unauthorized Process",
        "severity": "High",
        "process": unauthorized_proc
    }

    # Instruction 4: Export to formatted JSON
    with open("security_alert.json", "w") as file:
        json.dump(alert_data, file, indent=4)
    
    print("✅ Security alert generated: security_alert.json")
else:
    print("✅ System Audit Complete: No threats found.")
