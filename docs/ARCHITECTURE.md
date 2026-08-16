# 🏗️ System Architecture & 9-Model AI Flow
*Technical architecture of the AI-Powered GRC Automation System with 9-provider model support.*

---

## High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                   AI-POWERED GRC AUTOMATION ARCHITECTURE                    │
│                                                                             │
│  ┌────────────────────────┐        ┌─────────────────────────────────────┐  │
│  │   Security Telemetry   │        │            Splunk SIEM              │  │
│  │  - Failed Logins (CSV) │───────▶│     HTTP Event Collector (HEC)      │  │
│  │  - Malware Alerts (JSON│        │      - SPL Alert Detection          │  │
│  │  - CloudTrail (JSON)   │        │      - Event Correlation            │  │
│  └────────────────────────┘        └──────────────────┬──────────────────┘  │
│                                                       │                     │
│                                                       ▼                     │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                   UNIVERSAL 9-MODEL AI DISPATCH LAYER                 │  │
│  │                                                                       │  │
│  │  [OpenAI] | [Claude] | [Gemini] | [Groq] | [Mistral]                  │  │
│  │  [Kimi]   | [Qwen]   | [GLM]    | [Local Ollama (100% Free)]          │  │
│  │                                                                       │  │
│  │   ┌────────────────────────┐             ┌────────────────────────┐   │  │
│  │   │   risk_engine.py       │             │ compliance_copilot.py  │   │  │
│  │   │   - Dynamic Likelihood │             │ - ISO 27001 Gap Audit  │   │  │
│  │   │   - Dynamic Impact     │             │ - Policy Slicing       │   │  │
│  │   │   - Risk Score = L × I │             │ - Actionable Remediate │   │  │
│  │   └───────────┬────────────┘             └────────────┬───────────┘   │  │
│  │               │                                       │               │  │
│  │               ▼                                       ▼               │  │
│  │   ┌────────────────────────┐             ┌────────────────────────┐   │  │
│  │   │    mitre_mapper.py     │             │  dashboard_generator   │   │  │
│  │   │  - ATT&CK TTP Mapping  │             │  - Splunk / Grafana    │   │  │
│  │   └────────────────────────┘             └────────────────────────┘   │  │
│  └────────────────────────────────────────────────────┬──────────────────┘  │
│                                                       │                     │
│                                                       ▼                     │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                    OUTPUT & AUDIT EVIDENCE LAYER                      │  │
│  │                                                                       │  │
│  │   data/evidence/risk_register.csv        data/evidence/gap_analysis.json│  │
│  │   dashboards/splunk_dashboard.json       dashboards/grafana_dashboard.json│
│  └───────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```
