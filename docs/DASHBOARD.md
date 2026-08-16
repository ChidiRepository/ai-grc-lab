# 📊 Dashboard & Visualization Guide
*Splunk and Grafana visualization setup and panel queries.*

### Included Splunk Panels:
- **Risk Score Heatmap**: `index=grc_lab | stats count by risk_score severity | sort -risk_score`
- **Failed Logins Over Time**: `index=main severity=WARNING event="Failed login attempt" | timechart span=15m count by user`
- **Top Source IPs**: `index=main | top limit=10 src_ip`
- **MITRE ATT&CK Distribution**: `index=grc_lab mitre_id=* | stats count by mitre_id | sort -count`
