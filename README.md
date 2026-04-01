# ThinkerAI

<p align="center">
  <img src="https://img.shields.io/badge/Multi--Agent-7--Stage-purple?style=for-the-badge" alt="Multi-Agent 7-Stage Pipeline">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License MIT">
  <img src="https://img.shields.io/badge/Python-FastAPI-blue?style=for-the-badge" alt="FastAPI">
  <img src="https://img.shields.io/badge/Frontend-React/Vite-cyan?style=for-the-badge" alt="React/Vite">
</p>

> Transform chaotic content into structured intelligence. A production-ready multi-agent AI system that extracts claims, maps stakeholders, identifies incentives, classifies narratives, simulates impacts, and generates persona-aware strategies — all in one pipeline.


---

![gif](https://github.com/user-attachments/assets/5c57b88e-f855-4676-9e1d-d403c7658fe7)
<img width="3230" height="3670" alt="AI Content Intelligence - localhost" src="https://github.com/user-attachments/assets/decace63-d203-41e0-95f0-c1082882e4a2" />

## The Problem

Every day, you're bombarded with:
- **Tweets** making bold claims without evidence
- **Articles** with hidden agendas and subtle persuasion
- **Content** designed to manipulate rather than inform
- **Noise** that makes it impossible to see what's real

You need a way to quickly understand *what* a piece of content is really saying, *who* it affects, *why* it was created, and *what* you should do about it.

---

## The Solution

ThinkerAI is an **AI Content Intelligence Engine** that analyzes any content through a sophisticated 7-stage agent pipeline, delivering structured insights you can actually use.

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Content   │───▶│    Parse    │───▶│   Extract   │───▶│  Identify   │
│    Input    │    │             │    │   Claims    │    │Stakeholders │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                                                            │
       ┌────────────────────────────────────────────────────┘
       ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Map      │───▶│  Classify   │───▶│  Simulate   │───▶│   Generate  │
│ Incentives │    │  Narrative  │    │   Impact    │    │  Strategy   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

---

## Features

### 🔍 Content Parser
Normalizes raw input (text, tweets, URLs, image descriptions) into a structured format with detected entities and links.

### 📝 Claim Extractor
Extracts up to 5 explicit and implicit claims per content, classifying each as fact, opinion, prediction, or causal statement — with confidence levels.

### 👥 Stakeholder Identifier
Identifies all affected parties (companies, industries, governments, individuals) and their relationship to the content.

### 🎯 Incentive Mapper
Infers the motivations behind the content — financial, political, social, or reputational — with strength indicators.

### 📊 Narrative Classifier
Detects the underlying narrative type (fear-driven, hype-driven, informational, promotional, etc.) and measures emotional tone and persuasion level.

### 📈 Impact Simulator
Projects short-term (0-7 days), medium-term (1-4 weeks), and long-term (1-6 months) effects with likelihood indicators.

### ⚡ Strategy Generator
Generates up to 5 actionable recommendations tailored to your persona — no financial advice, no manipulation tactics.

---

## Supported Personas

| Persona | Use Case |
|---------|----------|
| `creator` | Content creators and influencers who need to understand narrative trends |
| `founder` | Entrepreneurs and business leaders making strategic decisions |
| `general_user` | Anyone seeking to understand and respond to content intelligently |

---

## API Reference

### Endpoint
```
POST /analyze
```

### Request

```json
{
  "content": "Just saw that TechCorp's new AI product is going to replace 50% of jobs. This is exactly what I warned about!",
  "persona": "founder"
}
```

### Response

```json
{
  "claims": [
    {
      "claim_text": "TechCorp's new AI product will replace 50% of jobs",
      "claim_type": "prediction",
      "confidence": "low"
    }
  ],
  "stakeholders": [
    {
      "name": "TechCorp",
      "type": "company",
      "relationship": "neutral",
      "reasoning": "Mentioned as the source of the technology"
    },
    {
      "name": "Employees",
      "type": "group",
      "relationship": "harmed",
      "reasoning": "Claim suggests job displacement"
    }
  ],
  "incentives": [
    {
      "stakeholder": "Content creator",
      "incentive_type": "social",
      "incentive_description": "Raise alarm about AI to build credibility",
      "strength": "moderate"
    }
  ],
  "narrative": {
    "narrative_type": "fear-driven",
    "emotional_tone": "negative",
    "persuasion_level": "high"
  },
  "impact": {
    "short_term_effects": [...],
    "medium_term_effects": [...],
    "long_term_effects": [...]
  },
  "strategy": {
    "suggested_actions": [
      {
        "title": "Verify the claim",
        "description": "Research TechCorp's actual product announcements before forming conclusions",
        "intent": "inform"
      }
    ]
  }
}
```

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/kairon007/thinkerai.git
cd thinkerai

# Install Python dependencies
pip install -r requirements.txt

# Configure your API key
cp .env.example .env
# Edit .env with your Z.AI API key

# Run the backend
uvicorn app.main:app --reload

# Run the frontend (in another terminal)
cd frontend && npm install && npm run dev
```

---

## Architecture

- **Backend**: FastAPI (Python 3.10+)
- **AI Engine**: Z.AI API (OpenAI-compatible)
- **Frontend**: React 18 + Vite
- **Data Validation**: Pydantic v2

---

## Why This Matters

- **For Researchers**: Analyze narrative patterns at scale
- **For Businesses**: Understand market sentiment and competitor positioning
- **For Developers**: Learn multi-agent AI system architecture
- **For Anyone**: Make better decisions about what you read and share

---

## License

MIT — Free to use, modify, and distribute.

---

## Connect

Built with care by [@kairon007](https://github.com/kairon007)

Star ⭐ if you find this useful!
