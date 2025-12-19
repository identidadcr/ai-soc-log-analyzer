import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI()

# Read logs FIRST (important)
with open("auth.log", "r") as f:
    logs = f.read()

# Professional SOC prompt
prompt = f"""
You are a senior SOC analyst.

Analyze the authentication logs below and produce a professional SOC report with:

- Executive summary (non-technical)
- Technical findings
- Identified threat type (mapped to MITRE ATT&CK if possible)
- Severity rating (LOW / MEDIUM / HIGH)
- Clear recommended actions

Be concise and structured.

Logs:
{logs}
"""

# Call OpenAI
    # MOCK AI REPORT (used when API quota is not available)
report = """
Executive Summary:
Multiple failed authentication attempts from a single IP indicate a possible brute-force attack.

Technical Findings:
- Repeated SSH login failures detected
- Source IP: 192.168.1.10
- Pattern suggests automated credential guessing

Threat Classification:
Credential Access – MITRE ATT&CK T1110 (Brute Force)

Severity:
MEDIUM

Recommended Actions:
- Block or rate-limit the offending IP
- Monitor authentication logs for further activity
- Enforce strong passwords and MFA
"""

# Print report
print("\n=== AI SECURITY REPORT ===\n")
print(report)

# Save TXT report
with open("ai_security_report.txt", "w") as f:
    f.write(report)

# Save JSON report
with open("ai_security_report.json", "w") as f:
    json.dump({"report": report}, f, indent=4)

print("\nReports saved successfully.")
