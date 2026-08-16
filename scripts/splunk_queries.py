import requests
import json
import argparse
from datetime import datetime
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

SAMPLE_EVENTS = [
    {"timestamp": "2026-05-02T10:15:23Z", "user": "admin", "src_ip": "192.168.1.100", "event": "Failed login attempt", "severity": "WARNING"},
    {"timestamp": "2026-05-02T10:16:45Z", "user": "admin", "src_ip": "192.168.1.100", "event": "Failed login attempt", "severity": "WARNING"},
    {"timestamp": "2026-05-02T10:16:45Z", "host": "WS-001", "malware": "Trojan.Win32.Generic", "event": "Malware detected", "severity": "CRITICAL"},
    {"timestamp": "2026-05-02T10:17:12Z", "user": "jdoe", "src_ip": "10.0.0.5", "event": "Successful login", "severity": "INFO"}
]

def send_event_to_splunk(hec_url, token, event_data, verify_ssl=False):
    """Send a single event to Splunk HEC endpoint."""
    headers = {"Authorization": f"Splunk {token}", "Content-Type": "application/json"}
    payload = {
        "time": int(datetime.now().timestamp()),
        "sourcetype": "grc_lab_json",
        "index": "main",
        "event": event_data
    }
    try:
        resp = requests.post(hec_url, headers=headers, data=json.dumps(payload), verify=verify_ssl, timeout=10)
        if resp.status_code == 200:
            print(f"  ✓ Sent to Splunk: {event_data.get('event', event_data)}")
        else:
            print(f"  ✗ Splunk returned status {resp.status_code}: {resp.text}")
    except Exception as e:
        print(f"  [Notice] Splunk connection: {e}")

def main():
    parser = argparse.ArgumentParser(description="Splunk HEC Ingestion Engine")
    parser.add_argument("--hec-url", default="https://localhost:8088/services/collector/event", help="Splunk HEC URL")
    parser.add_argument("--token", default="mock-token-grc", help="Splunk HEC Token")
    args = parser.parse_args()

    print(f"Connecting to Splunk HEC at {args.hec_url}...")
    for ev in SAMPLE_EVENTS:
        send_event_to_splunk(args.hec_url, args.token, ev)
    print("✓ Ingestion cycle completed.")

if __name__ == "__main__":
    main()
