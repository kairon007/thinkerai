"""
Analysis Pipeline - orchestrates the multi-agent system
"""
from typing import Optional
from app.agents.content_parser import parse_content
from app.agents.claim_extractor import extract_claims
from app.agents.stakeholder_identifier import identify_stakeholders
from app.agents.incentive_mapper import map_incentives
from app.agents.narrative_classifier import classify_narrative
from app.agents.impact_simulator import simulate_impact
from app.agents.strategy_generator import generate_strategy


async def run_analysis(content: str, content_type: Optional[str], persona: str) -> dict:
    """
    Run the full analysis pipeline.
    """
    # Step 1: Parse content
    parsed = await parse_content(content, content_type)

    # Step 2: Extract claims
    claims = await extract_claims(parsed)

    # Step 3: Identify stakeholders
    stakeholders = await identify_stakeholders(claims)

    # Step 4: Map incentives
    incentives = await map_incentives(stakeholders, claims)

    # Step 5: Classify narrative
    narrative = await classify_narrative(parsed, claims)

    # Step 6: Simulate impact
    impact = await simulate_impact(claims, stakeholders, incentives)

    # Step 7: Generate strategy
    strategy = await generate_strategy(
        parsed_content=parsed,
        claims=claims,
        stakeholders=stakeholders,
        incentives=incentives,
        narrative=narrative,
        impact=impact,
        persona=persona
    )

    return {
        "content": parsed,
        "claims": claims,
        "stakeholders": stakeholders,
        "incentives": incentives,
        "narrative": narrative,
        "impact": impact,
        "strategy": strategy,
    }
