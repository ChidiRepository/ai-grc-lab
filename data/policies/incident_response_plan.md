# Incident Response Plan
**Version:** 1.0
**Effective Date:** 2026-01-01
**Review Date:** 2027-01-01
**Owner:** CISO / Information Security Team
**Framework:** ISO 27001:2022 (A.16 — Information Security Incident Management)

---

## 1. Purpose & Scope

This plan establishes procedures for identification, containment, eradication, and recovery from information security incidents across all corporate networks, systems, and cloud tenants.

---

## 2. Incident Classification & SLAs

| Severity | Description | Target Response | Target Containment |
|---|---|---|---|
| **P1 — Critical** | Active ransomware, data breach, Domain Admin compromise | < 15 Minutes | < 1 Hour |
| **P2 — High** | Malware detection, unauthorized privilege escalation | < 1 Hour | < 4 Hours |
| **P3 — Medium** | Phishing attempt, repeated password failures | < 4 Hours | < 24 Hours |
| **P4 — Low** | Policy violations, minor spam alerts | < 24 Hours | < 72 Hours |

---

## 3. Six-Phase Response Lifecycle

1. **Preparation**: Maintain EDR tools, tested playbooks, and quarterly incident response simulations.
2. **Detection & Analysis**: Monitor Splunk SIEM alerts, triage with AI Risk Engine (`scripts/risk_engine.py`), and verify IoCs.
3. **Containment**: Isolate compromised endpoints (`WS-001`), revoke session tokens, and block malicious IPs on edge firewalls.
4. **Eradication**: Remove backdoors, patch vulnerable services, and verify host integrity.
5. **Recovery**: Restore from clean backups and conduct 72-hour heightened monitoring.
6. **Lessons Learned**: Publish post-incident report within 5 business days.
