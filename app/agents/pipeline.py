"""
Analysis Pipeline - orchestrates the multi-agent system
"""
import json
import logging
import hashlib
import os
from typing import Optional
from app.agents.content_parser import parse_content
from app.agents.claim_extractor import extract_claims
from app.agents.stakeholder_identifier import identify_stakeholders
from app.agents.incentive_mapper import map_incentives
from app.agents.narrative_classifier import classify_narrative
from app.agents.impact_simulator import simulate_impact
from app.agents.strategy_generator import generate_strategy

logger = logging.getLogger(__name__)

# Simple in-memory cache
_cache: dict[str, dict] = {}
CACHE_ENABLED = os.getenv("ENABLE_CACHE", "false").lower() == "true"


def _get_cache_key(content: str, persona: str) -> str:
    """Generate cache key from content and persona."""
    data = f"{content}:{persona}"
    return hashlib.sha256(data.encode()).hexdigest()


async def run_analysis(content: str, content_type: Optional[str], persona: str) -> dict:
    """
    Run the full analysis pipeline.
    """
    logger.info(f"Starting analysis with content type: {content_type}, persona: {persona}")

    # Check cache if enabled
    if CACHE_ENABLED:
        cache_key = _get_cache_key(content, persona)
        if cache_key in _cache:
            logger.info(f"Returning cached result for key: {cache_key[:8]}...")
            return _cache[cache_key]

    # Step 1: Parse content
    logger.info("Step 1: Parsing content...")
    parsed = await parse_content(content, content_type)
    logger.info(f"Parsed content: {json.dumps(parsed, indent=2)}")

    # Step 2: Extract claims
    logger.info("Step 2: Extracting claims...")
    claims = await extract_claims(parsed)
    logger.info(f"Extracted claims: {json.dumps(claims, indent=2)}")

    # Step 3: Identify stakeholders
    logger.info("Step 3: Identifying stakeholders...")
    stakeholders = await identify_stakeholders(claims)
    logger.info(f"Identified stakeholders: {json.dumps(stakeholders, indent=2)}")

    # Step 4: Map incentives
    logger.info("Step 4: Mapping incentives...")
    incentives = await map_incentives(stakeholders, claims)
    logger.info(f"Mapped incentives: {json.dumps(incentives, indent=2)}")

    # Step 5: Classify narrative
    logger.info("Step 5: Classifying narrative...")
    narrative = await classify_narrative(parsed, claims)
    logger.info(f"Classified narrative: {json.dumps(narrative, indent=2)}")

    # Step 6: Simulate impact
    logger.info("Step 6: Simulating impact...")
    impact = await simulate_impact(claims, stakeholders, incentives)
    logger.info(f"Simulated impact: {json.dumps(impact, indent=2)}")

    # Step 7: Generate strategy
    logger.info("Step 7: Generating strategy...")
    strategy = await generate_strategy(
        parsed_content=parsed,
        claims=claims,
        stakeholders=stakeholders,
        incentives=incentives,
        narrative=narrative,
        impact=impact,
        persona=persona
    )
    logger.info(f"Generated strategy: {json.dumps(strategy, indent=2)}")

    result = {
        "content": parsed,
        "claims": claims,
        "stakeholders": stakeholders,
        "incentives": incentives,
        "narrative": narrative,
        "impact": impact,
        "strategy": strategy,
    }

    logger.info(f"Final result: {json.dumps(result, indent=2)}")

    # Cache result if enabled
    if CACHE_ENABLED:
        cache_key = _get_cache_key(content, persona)
        _cache[cache_key] = result
        logger.info(f"Cached result with key: {cache_key[:8]}...")

    return result
