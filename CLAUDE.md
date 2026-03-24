# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an **AI Content Intelligence Engine** built with FastAPI. It analyzes content (tweets, links, text, images) through a multi-agent pipeline to extract claims, stakeholders, incentives, narrative patterns, impacts, and persona-based response strategies.

Core philosophy: `Content → Structured Understanding → Incentives → Impact → Action`

## Architecture

The system uses a 7-stage agent pipeline:

```
Input
↓
Content Parser (normalizes raw input to structured format)
↓
Claim Extractor (extracts explicit/implicit claims)
↓
Stakeholder Identifier (identifies impacted parties)
↓
Incentive Mapper (infers stakeholder incentives)
↓
Narrative Classifier (classifies narrative type, tone, persuasion level)
↓
Impact Simulator (projects short/medium/long-term effects)
↓
Strategy Generator (persona-aware response recommendations)
```

### Supported Personas
- `creator`
- `founder`
- `general_user`

## API Endpoints

- `POST /analyze` - Main analysis endpoint taking content and persona

## Development

Since this is a FastAPI project, common commands include:

```bash
# Install dependencies
pip install fastapi pydantic uvicorn

# Run the server
uvicorn main:app --reload

# Run tests (if pytest is used)
pytest
```

## JSON Schemas

The system uses these core schemas:
- **Content**: main_text, language, content_type, entities, links
- **Claims**: claim_text, claim_type (fact/opinion/prediction/causal), confidence
- **Stakeholders**: name, type, relationship, reasoning
- **Incentives**: stakeholder, incentive_type, strength
- **Narrative**: narrative_type, emotional_tone, persuasion_level
- **Impact**: short_term_effects, medium_term_effects, long_term_effects
- **Strategy**: suggested_actions with title, description, intent

All agent outputs return ONLY valid JSON.

## Key Design Rules

- Each agent has a specific, limited role
- Claims are limited to max 5 per content
- No financial advice or manipulation tactics in strategy recommendations
- Reasoning must be based only on extracted claims (no hallucination)
- Use cautious language for uncertain inferences
