# ⚠️ Risk Management & Scoring Methodology
*Quantitative and qualitative risk analysis framework.*

$$\text{Risk Score} = \text{Likelihood (1--5)} \times \text{Impact (1--5)}$$

### Severity Threshold Matrix

| Score Range | Severity Level | Action Required | Escalation SLA |
|---|---|---|---|
| **20 – 25** | 🔴 **Critical** | Immediate containment, CISO escalation, host isolation | < 1 Hour |
| **12 – 19** | 🟠 **High** | Targeted investigation, credential reset, firewall block | < 4 Hours |
| **6 – 11** | 🟡 **Medium** | Standard SOC triage, automated ticket dispatch | < 24 Hours |
| **1 – 5** | 🟢 **Low** | Routine logging, weekly digest review | < 72 Hours |
