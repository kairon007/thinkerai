# ThinkerAI - AI Content Intelligence Engine

An AI-powered system that analyzes content (tweets, links, text, images) through a multi-agent pipeline to extract structured insights, identify stakeholders, map incentives, classify narratives, simulate impacts, and generate persona-aware response strategies.

## Core Philosophy

```
Content → Structured Understanding → Incentives → Impact → Action
```

## Features

- **Content Parsing** - Normalize raw input into structured format
- **Claim Extraction** - Extract explicit and implicit claims
- **Stakeholder Identification** - Identify impacted parties and their relationships
- **Incentive Mapping** - Infer stakeholder motivations and incentives
- **Narrative Classification** - Classify narrative type, tone, and persuasion level
- **Impact Simulation** - Project short/medium/long-term effects
- **Strategy Generation** - Generate persona-aware response recommendations

## Supported Personas

- `creator` - Content creators and influencers
- `founder` - Entrepreneurs and business leaders
- `general_user` - General audience

## API Endpoint

```
POST /analyze
```

### Request

```json
{
  "content": "Your content here",
  "persona": "founder"
}
```

### Response

Returns structured analysis including claims, stakeholders, incentives, narrative, impact, and strategy recommendations.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload
```

## Tech Stack

- **Backend**: FastAPI (Python)
- **AI Integration**: Z.AI API (OpenAI-compatible)
- **Frontend**: React + Vite

## License

MIT