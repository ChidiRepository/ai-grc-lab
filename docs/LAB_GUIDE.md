# 🛠️ Step-by-Step 9-Model Deployment Guide
*Comprehensive guide to deploying and verifying with your choice of 9 AI models.*

---

## 🤖 Selecting Your AI Provider

The project features a universal LLM dispatch layer. Configure any one of the following 9 providers in your `.env` file:

### 1. OpenAI (Default)
```bash
export OPENAI_API_KEY="sk-..."
python scripts/risk_engine.py --provider openai --model gpt-4o
```

### 2. Anthropic Claude
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
python scripts/risk_engine.py --provider anthropic --model claude-3-5-sonnet-20241022
```

### 3. Google Gemini
```bash
export GEMINI_API_KEY="AIza..."
python scripts/risk_engine.py --provider gemini --model gemini-1.5-pro
```

### 4. Groq (Ultra-Fast)
```bash
export GROQ_API_KEY="gsk_..."
python scripts/risk_engine.py --provider groq --model llama-3.3-70b-versatile
```

### 5. Mistral AI
```bash
export MISTRAL_API_KEY="..."
python scripts/risk_engine.py --provider mistral --model mistral-large-latest
```

### 6. Kimi / Moonshot AI
```bash
export MOONSHOT_API_KEY="..."
python scripts/risk_engine.py --provider kimi --model moonshot-v1-128k
```

### 7. Qwen / Alibaba Cloud
```bash
export DASHSCOPE_API_KEY="sk-..."
python scripts/risk_engine.py --provider qwen --model qwen-max
```

### 8. GLM / Zhipu AI
```bash
export ZHIPUAI_API_KEY="..."
python scripts/risk_engine.py --provider glm --model glm-4-plus
```

### 9. Local Ollama (100% Free & Offline)
```bash
# Run locally with zero cloud API keys:
ollama run llama3:8b
python scripts/risk_engine.py --provider ollama --model llama3:8b
```
