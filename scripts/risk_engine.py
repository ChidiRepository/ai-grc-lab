import os
import json
import argparse
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

# Deterministic offline fallback if no network/key is available
OFFLINE_HEURISTICS = {
    "brute force": {"Likelihood": 4, "Impact": 5, "MITRE_ATTACK": "T1110", "Mitigation": "Enforce MFA and lock account after 5 attempts"},
    "failed login": {"Likelihood": 3, "Impact": 4, "MITRE_ATTACK": "T1110", "Mitigation": "Verify IP reputation and inspect auth logs"},
    "malware": {"Likelihood": 3, "Impact": 5, "MITRE_ATTACK": "T1203", "Mitigation": "Isolate endpoint and run comprehensive AV scan"},
    "trojan": {"Likelihood": 4, "Impact": 5, "MITRE_ATTACK": "T1203", "Mitigation": "Kill process and remove persistence mechanisms"},
    "vpn": {"Likelihood": 2, "Impact": 3, "MITRE_ATTACK": "T1078", "Mitigation": "Review GeoIP logs and revoke stale sessions"},
    "cloudtrail": {"Likelihood": 3, "Impact": 4, "MITRE_ATTACK": "T1078", "Mitigation": "Audit IAM access keys and enforce least privilege"},
}

def call_llm(prompt, provider="openai", model="gpt-4o"):
    """Universal LLM Dispatcher supporting 9 model providers."""
    # 1. Local Ollama (No API Key Required)
    if provider == "ollama":
        try:
            host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
            resp = requests.post(
                f"{host}/api/generate",
                json={"model": model or "llama3:8b", "prompt": prompt, "stream": False, "format": "json"},
                timeout=15
            )
            if resp.status_code == 200:
                return resp.json().get("response", "")
        except Exception as e:
            print(f"  [Notice] Ollama local call fallback: {e}")

    # 2. OpenAI
    elif provider == "openai":
        key = os.getenv("OPENAI_API_KEY")
        if key and not key.startswith("sk-place"):
            try:
                import openai
                if hasattr(openai, "OpenAI"):
                    client = openai.OpenAI(api_key=key)
                    resp = client.chat.completions.create(
                        model=model or "gpt-4o",
                        messages=[{"role": "user", "content": prompt}],
                        temperature=0.2
                    )
                    return resp.choices[0].message.content
            except Exception as e:
                print(f"  [Notice] OpenAI call fallback: {e}")

    # 3. Anthropic Claude
    elif provider == "anthropic":
        key = os.getenv("ANTHROPIC_API_KEY")
        if key:
            try:
                resp = requests.post(
                    "https://api.anthropic.com/v1/messages",
                    headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
                    json={"model": model or "claude-3-5-sonnet-20241022", "max_tokens": 1000, "messages": [{"role": "user", "content": prompt}]},
                    timeout=15
                )
                if resp.status_code == 200:
                    return resp.json()["content"][0]["text"]
            except Exception as e:
                print(f"  [Notice] Anthropic call fallback: {e}")

    # 4. Google Gemini
    elif provider == "gemini":
        key = os.getenv("GEMINI_API_KEY")
        if key:
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model or 'gemini-1.5-pro'}:generateContent?key={key}"
                resp = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=15)
                if resp.status_code == 200:
                    return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
            except Exception as e:
                print(f"  [Notice] Gemini call fallback: {e}")

    # 5. Groq (Ultra-Fast)
    elif provider == "groq":
        key = os.getenv("GROQ_API_KEY")
        if key:
            try:
                resp = requests.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    json={"model": model or "llama-3.3-70b-versatile", "messages": [{"role": "user", "content": prompt}], "temperature": 0.2},
                    timeout=10
                )
                if resp.status_code == 200:
                    return resp.json()["choices"][0]["message"]["content"]
            except Exception as e:
                print(f"  [Notice] Groq call fallback: {e}")

    # 6. Mistral AI
    elif provider == "mistral":
        key = os.getenv("MISTRAL_API_KEY")
        if key:
            try:
                resp = requests.post(
                    "https://api.mistral.ai/v1/chat/completions",
                    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    json={"model": model or "mistral-large-latest", "messages": [{"role": "user", "content": prompt}], "temperature": 0.2},
                    timeout=15
                )
                if resp.status_code == 200:
                    return resp.json()["choices"][0]["message"]["content"]
            except Exception as e:
                print(f"  [Notice] Mistral call fallback: {e}")

    # 7. Kimi / Moonshot AI
    elif provider == "kimi":
        key = os.getenv("MOONSHOT_API_KEY")
        if key:
            try:
                resp = requests.post(
                    "https://api.moonshot.cn/v1/chat/completions",
                    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    json={"model": model or "moonshot-v1-128k", "messages": [{"role": "user", "content": prompt}], "temperature": 0.2},
                    timeout=15
                )
                if resp.status_code == 200:
                    return resp.json()["choices"][0]["message"]["content"]
            except Exception as e:
                print(f"  [Notice] Kimi call fallback: {e}")

    # 8. Qwen / Alibaba Cloud DashScope
    elif provider == "qwen":
        key = os.getenv("DASHSCOPE_API_KEY")
        if key:
            try:
                resp = requests.post(
                    "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
                    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    json={"model": model or "qwen-max", "messages": [{"role": "user", "content": prompt}], "temperature": 0.2},
                    timeout=15
                )
                if resp.status_code == 200:
                    return resp.json()["choices"][0]["message"]["content"]
            except Exception as e:
                print(f"  [Notice] Qwen call fallback: {e}")

    # 9. GLM / Zhipu AI
    elif provider == "glm":
        key = os.getenv("ZHIPUAI_API_KEY")
        if key:
            try:
                resp = requests.post(
                    "https://open.bigmodel.cn/api/paas/v4/chat/completions",
                    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    json={"model": model or "glm-4-plus", "messages": [{"role": "user", "content": prompt}], "temperature": 0.2},
                    timeout=15
                )
                if resp.status_code == 200:
                    return resp.json()["choices"][0]["message"]["content"]
            except Exception as e:
                print(f"  [Notice] GLM call fallback: {e}")

    return None

def analyze_alert(alert_text, provider="openai", model="gpt-4o"):
    """Evaluate alert risk with multi-provider LLM or heuristic fallback."""
    prompt = f"Analyze this security alert: '{alert_text}'. Return strict JSON with: Likelihood (1-5 integer), Impact (1-5 integer), Justification (string), MITRE_ATTACK (string), Mitigation (string)."
    
    raw = call_llm(prompt, provider=provider, model=model)
    if raw:
        try:
            cleaned = raw.strip()
            if cleaned.startswith(chr(96) * 3):
                cleaned = cleaned.split("
", 1)[1].rsplit(chr(96) * 3, 1)[0].strip()
            return json.loads(cleaned)
        except Exception:
            pass

    # Deterministic Heuristic Fallback
    lower = alert_text.lower()
    for trigger, data in OFFLINE_HEURISTICS.items():
        if trigger in lower:
            return {
                "Likelihood": data["Likelihood"],
                "Impact": data["Impact"],
                "Justification": f"Heuristic match for '{trigger}' activity.",
                "MITRE_ATTACK": data["MITRE_ATTACK"],
                "Mitigation": data["Mitigation"]
            }
    
    return {"Likelihood": 2, "Impact": 2, "Justification": "Standard baseline security event.", "MITRE_ATTACK": "T1078", "Mitigation": "Monitor baseline telemetry."}

def generate_risk_register(alerts, provider="openai", model="gpt-4o"):
    """Generate structured Risk Register DataFrame."""
    records = []
    for alert in alerts:
        res = analyze_alert(alert, provider=provider, model=model)
        l = int(res.get("Likelihood", 2))
        i = int(res.get("Impact", 2))
        score = l * i
        sev = "CRITICAL" if score >= 20 else "HIGH" if score >= 12 else "MEDIUM" if score >= 6 else "LOW"
        records.append({
            "Alert": alert,
            "Likelihood": l,
            "Impact": i,
            "Risk_Score": score,
            "Severity": sev,
            "Justification": res.get("Justification", "N/A"),
            "MITRE_ATTACK": res.get("MITRE_ATTACK", "T1078"),
            "Mitigation": res.get("Mitigation", "Enforce security baseline")
        })
    return pd.DataFrame(records)

def main():
    parser = argparse.ArgumentParser(description="Multi-Model AI GRC Risk Engine (9 Models)")
    parser.add_argument("--provider", default="openai", choices=["openai", "anthropic", "gemini", "groq", "mistral", "kimi", "qwen", "glm", "ollama"], help="AI Provider")
    parser.add_argument("--model", default="gpt-4o", help="Model name")
    parser.add_argument("--output", default="data/evidence/risk_register.csv", help="Output CSV path")
    args = parser.parse_args()

    sample_alerts = [
        "Brute force attack on admin account from IP 192.168.1.100",
        "Malware detected: Trojan.Win32.Generic on host WS-001",
        "Unauthorized access attempt from VPN for user jdoe",
        "CloudTrail alert: CreateUser backdoor_user from unauthorized IP 10.0.0.1"
    ]

    print(f"🚀 Running AI Risk Engine with [{args.provider.upper()}] model: {args.model}...")
    df = generate_risk_register(sample_alerts, provider=args.provider, model=args.model)
    os.makedirs(os.path.dirname(args.output) if os.path.dirname(args.output) else ".", exist_ok=True)
    df.to_csv(args.output, index=False)
    print(f"✓ Risk register saved to: {args.output}
")
    print(df[["Alert", "Risk_Score", "Severity", "MITRE_ATTACK"]].to_string(index=False))

if __name__ == "__main__":
    main()
