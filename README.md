# 🚀 AI-Powered GRC Portfolio Project
*An end-to-end framework for automating Governance, Risk, and Compliance (GRC) using Splunk SIEM, Multi-Model AI (OpenAI, Claude, Gemini, Groq, Mistral, Kimi, Qwen, GLM, Ollama), Python 3.11+, and ISO 27001:2022.*

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python) ![Splunk](https://img.shields.io/badge/Splunk-Free_Tier-green) ![AI](https://img.shields.io/badge/AI_Engine-openai-orange) ![ISO27001](https://img.shields.io/badge/Framework-ISO_27001-blueviolet) ![License](https://img.shields.io/badge/License-MIT-lightgrey) ![CI](https://img.shields.io/badge/CI-GitHub_Actions-2088FF)

---

## 🎯 Overview

This portfolio project demonstrates how modern AI and security automation can modernize enterprise GRC functions across **9 supported AI providers**:

- **AI-Driven Risk Scoring** — Ingest security telemetry, calculate dynamic Risk Scores (Likelihood × Impact) using **openai (gpt-4o)** or local Ollama, and map alerts to MITRE ATT&CK techniques.
- **Automated Compliance Gap Analysis** — Evaluate organizational security policies against ISO 27001:2022 controls and generate actionable remediation roadmaps.
- **SIEM & Visualization** — Ingest security events into Splunk HEC and visualize compliance posture and risk heatmaps in Splunk and Grafana.
- **Audit Evidence Engine** — Automatically compile audit-ready CSV, JSON, and PDF evidence packages for certification audits.

> Built by **ChidiRepository** (Chidi Esonwune) as an applied portfolio showcasing AI-enabled Security Operations & GRC Automation.

---

## 🤖 9 Supported AI Providers & Models

Choose whichever model provider you have access to or run 100% locally with zero cloud API keys:

| Provider | Supported Models | Environment Variable | Best Use Case |
|---|---|---|---|
| **OpenAI** | `gpt-4o`, `gpt-4-turbo`, `gpt-4o-mini` | `OPENAI_API_KEY` | Enterprise standard JSON evaluation |
| **Anthropic Claude** | `claude-3-5-sonnet-20241022`, `claude-3-5-haiku` | `ANTHROPIC_API_KEY` | Deep policy document nuance analysis |
| **Google Gemini** | `gemini-1.5-pro`, `gemini-1.5-flash` | `GEMINI_API_KEY` | 1M+ token context window for massive ISMS trees |
| **Groq** | `llama-3.3-70b-versatile`, `mixtral-8x7b` | `GROQ_API_KEY` | Ultra-low latency real-time alert triage |
| **Mistral AI** | `mistral-large-latest`, `mistral-small` | `MISTRAL_API_KEY` | European sovereign enterprise compliance |
| **Kimi (Moonshot)** | `moonshot-v1-128k`, `moonshot-v1-32k` | `MOONSHOT_API_KEY` | 128k long-context policy cross-referencing |
| **Qwen (Alibaba)** | `qwen-max`, `qwen-plus`, `qwen2.5-72b` | `DASHSCOPE_API_KEY` | SOTA multilingual cybersecurity reasoning |
| **GLM (Zhipu AI)** | `glm-4-plus`, `glm-4-air`, `glm-4-flash` | `ZHIPUAI_API_KEY` | Bilingual enterprise policy audit engine |
| **Local Ollama** | `llama3:8b`, `qwen2.5:7b`, `mistral:7b` | None (Local `http://localhost:11434`) | **100% Free, Private & Offline** |

---

## 📁 Repository Structure

```
ai-grc-lab/
├── .github/workflows/     # Automated CI/CD test matrix pipeline (Python 3.11 & 3.12)
├── docs/                  # Architectural diagrams, setup guides, and ISO 27001 specifications
│   ├── ARCHITECTURE.md
│   ├── LAB_GUIDE.md
│   ├── GOVERNANCE.md
│   ├── RISK_MANAGEMENT.md
│   ├── COMPLIANCE.md
│   ├── AI_FEATURES.md
│   └── DASHBOARD.md
├── scripts/               # Production Python automation engines
│   ├── risk_engine.py           # 9-Provider AI alert scoring and risk register builder
│   ├── compliance_copilot.py    # 9-Provider ISO 27001 policy gap analyzer
│   ├── mitre_mapper.py          # Threat intelligence technique classifier
│   ├── splunk_queries.py        # Splunk HEC ingestion engine
│   └── dashboard_generator.py   # Splunk and Grafana JSON dashboard generator
├── data/
│   ├── logs/              # Authentication CSVs, malware telemetry, and CloudTrail logs
│   ├── policies/          # ISO 27001 Access Control & Incident Response Policies
│   └── evidence/          # Audit reports and access review artifacts
├── dashboards/            # Splunk and Grafana dashboard JSON configurations
├── tests/                 # Unit test suites (100% pass rate with unittest.mock)
├── .env.example           # 9-Provider environment variable template
├── .gitignore             # Python, environment, and secret exclusions
├── requirements.txt       # Project dependencies
└── LICENSE                # MIT License
```

---

## 🚀 Quick Start

```bash
# 1. Clone your repository
git clone https://github.com/ChidiRepository/ai-grc-lab.git
cd ai-grc-lab

# 2. Set up virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment (choose your preferred provider)
cp .env.example .env
export OPENAI_API_KEY="your-api-key-here"

# 5. Run the Risk Engine & Compliance Copilot
python scripts/risk_engine.py --provider openai --model gpt-4o
python scripts/compliance_copilot.py --provider openai --model gpt-4o
python -m pytest tests/ -v
```

See [docs/LAB_GUIDE.md](docs/LAB_GUIDE.md) for full step-by-step deployment instructions.

---

## 🛠️ Technology Stack

| Component | Technology | Role |
|---|---|---|
| **SIEM & Telemetry** | Splunk Free Tier (HEC) | Real-time event log ingestion & SPL search |
| **AI Risk & Copilot Engine** | OpenAI, Claude, Gemini, Groq, Mistral, Kimi, Qwen, GLM, Ollama | Multi-provider automated risk & gap evaluation |
| **Programming Language** | Python 3.11+ | Automation engines, data manipulation (`pandas`) |
| **Regulatory Framework** | ISO/IEC 27001:2022 | Information Security Management System (ISMS) controls |
| **Threat Intelligence** | MITRE ATT&CK® Enterprise | Kill-chain & technique mapping |
| **Visualization** | Grafana & Splunk Dashboards | Executive compliance & risk heatmaps |
| **CI/CD** | GitHub Actions | Automated linting, test suites, and validation |

---

## 📄 License & Attribution

MIT License — see [LICENSE](LICENSE) for details. Created by Chidi Esonwune.
