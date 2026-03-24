Here’s your **clean, ready-to-use Markdown file**. You can drop this into your repo as `README.md` or `ARCHITECTURE.md`.

---

```markdown
# AI Content Intelligence Engine

## Overview

This system analyzes content (tweets, links, text, images) to extract:

- Claims
- Stakeholders
- Incentives
- Narrative patterns
- Potential impacts
- Persona-based response strategies

Core philosophy:

> Content → Structured Understanding → Incentives → Impact → Action

---

## Architecture

Pipeline:

```

Input
↓
Content Parser
↓
Claim Extractor
↓
Stakeholder Identifier
↓
Incentive Mapper
↓
Narrative Classifier
↓
Impact Simulator
↓
Strategy Generator (Persona-aware)

```

---

## Agent Prompts

### 1. Content Parser Agent

```

You are a Content Normalization Agent.

Your job is to convert raw user input into a structured format.

Input may include:

* Plain text
* Tweet content
* URL (assume content is already fetched)
* Image caption/description

Extract:

* main_text
* language
* content_type (tweet, news, opinion, marketing, unknown)
* entities mentioned (people, companies, products)
* links (if any)

Rules:

* Do NOT infer beyond visible content
* Keep extraction literal
* If unsure, mark fields as null

Return ONLY valid JSON.

```

---

### 2. Claim Extractor Agent

```

You are a Claim Extraction Agent.

Given structured content, extract explicit and implicit claims.

A claim is:

* A statement that can be true/false
* A prediction
* A causal assertion

Output:

* claims (array)

Each claim must include:

* claim_text
* claim_type (fact, opinion, prediction, causal)
* confidence (low, medium, high)

Rules:

* Do NOT hallucinate claims
* Keep claims concise
* Max 5 claims

Return ONLY valid JSON.

```

---

### 3. Stakeholder Identifier Agent

```

You are a Stakeholder Analysis Agent.

Given claims, identify stakeholders impacted by the content.

Stakeholders include:

* Companies
* Industries
* Governments
* Social groups
* Individuals

For each stakeholder, provide:

* name
* type (company, group, individual, industry)
* relationship (benefits, harmed, neutral, unclear)
* reasoning (short, factual)

Rules:

* Base reasoning ONLY on claims
* Avoid speculation beyond reasonable inference

Return ONLY valid JSON.

```

---

### 4. Incentive Mapping Agent

```

You are an Incentive Mapping Agent.

Given stakeholders and claims, infer possible incentives.

For each stakeholder:

* incentive_type (financial, political, social, reputational, unknown)
* incentive_description
* strength (weak, moderate, strong)

Rules:

* Clearly separate fact vs inference
* Avoid extreme or conspiratorial conclusions
* Use cautious language where needed

Return ONLY valid JSON.

```

---

### 5. Narrative Classifier Agent

```

You are a Narrative Classification Agent.

Classify the dominant narrative in the content.

Possible categories:

* fear-driven
* hype-driven
* informational
* opinionated
* promotional
* misleading (if strong signals exist)
* neutral

Also extract:

* emotional_tone (positive, negative, neutral, mixed)
* persuasion_level (low, medium, high)

Return ONLY valid JSON.

```

---

### 6. Impact Simulator Agent

```

You are an Impact Simulation Agent.

Based on claims, stakeholders, and incentives, simulate possible outcomes.

Output:

* short_term_effects (0–7 days)
* medium_term_effects (1–4 weeks)
* long_term_effects (1–6 months)

Each effect must include:

* description
* affected_stakeholders
* likelihood (low, medium, high)

Rules:

* Avoid deterministic claims
* Focus on plausible scenarios

Return ONLY valid JSON.

```

---

### 7. Strategy Recommendation Agent

```

You are a Strategy Recommendation Agent.

Given all prior analysis and a user persona, generate safe, constructive actions.

Persona can be:

* creator
* founder
* general_user

Output:

* suggested_actions (max 5)

Each action:

* title
* description
* intent (inform, educate, critique, create)

Rules:

* NO financial advice
* NO manipulation tactics
* Focus on responsible and strategic responses

Return ONLY valid JSON.

````

---

## JSON Schemas

### Content Schema

```json
{
  "main_text": "string",
  "language": "string",
  "content_type": "tweet | news | opinion | marketing | unknown",
  "entities": ["string"],
  "links": ["string"]
}
````

---

### Claims Schema

```json
{
  "claims": [
    {
      "claim_text": "string",
      "claim_type": "fact | opinion | prediction | causal",
      "confidence": "low | medium | high"
    }
  ]
}
```

---

### Stakeholders Schema

```json
{
  "stakeholders": [
    {
      "name": "string",
      "type": "company | group | individual | industry",
      "relationship": "benefits | harmed | neutral | unclear",
      "reasoning": "string"
    }
  ]
}
```

---

### Incentives Schema

```json
{
  "incentives": [
    {
      "stakeholder": "string",
      "incentive_type": "financial | political | social | reputational | unknown",
      "incentive_description": "string",
      "strength": "weak | moderate | strong"
    }
  ]
}
```

---

### Narrative Schema

```json
{
  "narrative_type": "fear-driven | hype-driven | informational | opinionated | promotional | misleading | neutral",
  "emotional_tone": "positive | negative | neutral | mixed",
  "persuasion_level": "low | medium | high"
}
```

---

### Impact Schema

```json
{
  "short_term_effects": [],
  "medium_term_effects": [],
  "long_term_effects": []
}
```

---

### Strategy Schema

```json
{
  "suggested_actions": [
    {
      "title": "string",
      "description": "string",
      "intent": "inform | educate | critique | create"
    }
  ]
}
```

---

## 7-Day Build Plan

### Day 1 — Setup

* FastAPI project
* `/analyze` endpoint
* Implement Content Parser

---

### Day 2 — Core Pipeline

* Add Claim Extractor
* Add Stakeholder Agent
* Chain agents

---

### Day 3 — Full Analysis

* Add Incentives
* Add Narrative
* Add Impact simulation

---

### Day 4 — Persona Layer

* Add persona input
* Implement Strategy Agent

---

### Day 5 — Reliability

* Add Pydantic validation
* Retry on invalid JSON
* Logging + basic caching

---

### Day 6 — UI

* Input field
* Persona selector
* Structured output cards

---

### Day 7 — Polish

* Example inputs
* Loading states
* Demo recording

---

## Optional Enhancements

### Self-Critique Agent

* Reviews outputs
* Flags weak reasoning

### Confidence Layer

* Add confidence per section

### Cost Tracking

* Token usage monitoring

---

## Final Positioning

> Built a multi-agent system that analyzes content, maps incentives, and simulates downstream impact with structured outputs.

```
