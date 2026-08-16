import argparse
import json
import os

MITRE_TECHNIQUES = {
    "brute force": {"id": "T1110", "name": "Brute Force", "tactic": "Credential Access"},
    "failed login": {"id": "T1110", "name": "Brute Force", "tactic": "Credential Access"},
    "password spray": {"id": "T1110.003", "name": "Password Spraying", "tactic": "Credential Access"},
    "malware": {"id": "T1203", "name": "Exploitation for Client Execution", "tactic": "Execution"},
    "trojan": {"id": "T1203", "name": "Exploitation for Client Execution", "tactic": "Execution"},
    "ransomware": {"id": "T1486", "name": "Data Encrypted for Impact", "tactic": "Impact"},
    "unauthorized access": {"id": "T1078", "name": "Valid Accounts", "tactic": "Defense Evasion"},
    "privilege escalation": {"id": "T1068", "name": "Exploitation for Privilege Escalation", "tactic": "Privilege Escalation"},
    "lateral movement": {"id": "T1021", "name": "Remote Services", "tactic": "Lateral Movement"},
    "data exfiltration": {"id": "T1041", "name": "Exfiltration Over C2 Channel", "tactic": "Exfiltration"},
    "phishing": {"id": "T1566", "name": "Phishing", "tactic": "Initial Access"},
    "powershell": {"id": "T1059.001", "name": "PowerShell", "tactic": "Execution"},
    "cloudtrail": {"id": "T1078.004", "name": "Cloud Accounts", "tactic": "Initial Access"}
}

def map_to_mitre(alert_text):
    """Map alert text to standardized MITRE ATT&CK techniques."""
    lower = alert_text.lower()
    matches = []
    for keyword, tech in MITRE_TECHNIQUES.items():
        if keyword in lower:
            matches.append(tech)
    
    if not matches:
        return [{"id": "T1078", "name": "Valid Accounts (Generic)", "tactic": "Defense Evasion"}]
    
    unique = []
    seen = set()
    for m in matches:
        if m["id"] not in seen:
            seen.add(m["id"])
            unique.append(m)
    return unique

def main():
    parser = argparse.ArgumentParser(description="MITRE ATT&CK Technique Mapper")
    parser.add_argument("--alert", default="Brute force login detected on admin account", help="Alert text")
    parser.add_argument("--output", default=None, help="Optional output JSON path")
    args = parser.parse_args()

    techniques = map_to_mitre(args.alert)
    result = {"alert": args.alert, "mapped_techniques": techniques}
    print(f"Alert: {args.alert}")
    for t in techniques:
        print(f"  ✓ [{t['id']}] {t['name']} (Tactic: {t['tactic']})")

    if args.output:
        os.makedirs(os.path.dirname(args.output) if os.path.dirname(args.output) else ".", exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
        print(f"Saved to {args.output}")

if __name__ == "__main__":
    main()
