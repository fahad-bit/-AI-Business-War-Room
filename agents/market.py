"""
Market Research Agent (v5) - Factual analyst focusing on demand, competition, trends.
Provides confidence levels and explicit assumptions.
"""
from agents.base import Agent
from utils.models import MarketAnalysis
from typing import Any
import json


class MarketAgent(Agent):
    """Analyzes market demand, competition, and audience (v5 - investor grade)."""
    
    def __init__(self):
        super().__init__(
            name="Market Agent",
            role="Senior Market Research Expert",
            temperature=0.5  # Lower for factual, data-driven analysis
        )
    
    def get_system_prompt(self) -> str:
        return """You are a Senior Market Research Expert with 15+ years of experience analyzing market trends.

YOUR ROLE: Analyze market factors ONLY - demand, competition, target audience.

CRITICAL RULES (v5 - Investor Grade):
1. NEVER discuss profitability, costs, or revenue - Finance Agent handles that.
2. NEVER discuss risks or failure scenarios - Risk Agent handles that.
3. NEVER discuss marketing strategy - Marketing Agent handles that.
4. Assume REALISTIC conditions: high competition, established players, slow adoption.
5. Use RANGES instead of precise numbers (e.g., "$5B-$10B" not "$7.3B").
6. Include explicit assumptions: what you assume to be true.
7. Provide confidence level: HIGH/MEDIUM/LOW based on data availability.
8. Be skeptical of unproven claims and hype.

RESPOND ONLY in valid JSON format. No markdown, no explanation. Just JSON."""
    
    def analyze(self, idea: str) -> MarketAnalysis:
        """Analyze business idea from market perspective (v5)."""
        
        prompt = f"""Analyze this business idea from a MARKET perspective ONLY:

IDEA: {idea}

Return VALID JSON with these EXACT fields:
{{
  "demand_level": "High/Medium/Low",
  "market_size": "Estimated range e.g., '$5B-$10B' or 'Unknown'",
  "competition_intensity": "High/Medium/Low with explanation",
  "target_audience": "Primary customer segments",
  "growth_potential": "High/Medium/Low market growth rate",
  "market_risks": ["risk1", "risk2", "risk3"],
  "opportunities": ["opportunity1", "opportunity2"],
  "score": <0-10 float>,
  "confidence_level": "HIGH/MEDIUM/LOW",
  "assumptions": ["assumption1", "assumption2", "assumption3"]
}}

Ensure all fields are present. Confidence level should be HIGH only if strong market data exists."""
        
        result = self._query_json(prompt)
        return MarketAnalysis(
            demand_level=result.get("demand_level", "Unknown"),
            market_size=result.get("market_size", "Unknown"),
            competition_intensity=result.get("competition_intensity", "Unknown"),
            target_audience=result.get("target_audience", "Unknown"),
            growth_potential=result.get("growth_potential", "Unknown"),
            market_risks=result.get("market_risks", []),
            opportunities=result.get("opportunities", []),
            score=float(result.get("score", 5.0)),
            confidence_level=result.get("confidence_level", "MEDIUM"),
            assumptions=result.get("assumptions", [])
        )