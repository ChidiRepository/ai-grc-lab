import json
import argparse
import os

def generate_splunk_dashboard(output_path):
    """Generate valid Splunk dashboard JSON configuration."""
    dashboard = {
        "title": "AI-Powered GRC Dashboard",
        "description": "Risk, Telemetry, and Compliance Visibility",
        "version": "1.1",
        "panels": [
            {
                "title": "Risk Score Heatmap",
                "type": "heatmap",
                "search": "index=grc_lab | stats count by risk_score severity | sort -risk_score"
            },
            {
                "title": "Failed Logins Over Time",
                "type": "line",
                "search": "index=main severity=WARNING event='Failed login attempt' | timechart span=15m count by user"
            },
            {
                "title": "Top Source IPs",
                "type": "bar",
                "search": "index=main | top limit=10 src_ip"
            },
            {
                "title": "MITRE ATT&CK Distribution",
                "type": "pie",
                "search": "index=grc_lab mitre_id=* | stats count by mitre_id | sort -count"
            }
        ]
    }
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(dashboard, f, indent=2)
    print(f"✓ Splunk dashboard saved to: {output_path}")

def generate_grafana_dashboard(output_path):
    """Generate valid Grafana dashboard JSON configuration."""
    dashboard = {
        "title": "AI-Powered GRC Compliance & Risk Dashboard",
        "uid": "grc-ai-001",
        "version": 1,
        "schemaVersion": 36,
        "panels": [
            {
                "id": 1,
                "title": "Risk Score Distribution",
                "type": "barchart",
                "gridPos": {"h": 8, "w": 12, "x": 0, "y": 0}
            },
            {
                "id": 2,
                "title": "Overall ISO 27001 Compliance",
                "type": "gauge",
                "gridPos": {"h": 8, "w": 12, "x": 12, "y": 0}
            }
        ]
    }
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(dashboard, f, indent=2)
    print(f"✓ Grafana dashboard saved to: {output_path}")

def main():
    parser = argparse.ArgumentParser(description="Generate GRC Dashboard Configs")
    parser.add_argument("--splunk-out", default="dashboards/splunk_dashboard.json")
    parser.add_argument("--grafana-out", default="dashboards/grafana_dashboard.json")
    args = parser.parse_args()

    generate_splunk_dashboard(args.splunk_out)
    generate_grafana_dashboard(args.grafana_out)

if __name__ == "__main__":
    main()
