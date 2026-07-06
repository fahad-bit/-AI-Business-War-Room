"""
Marketing Agent (v5) - Realistic growth strategy under real constraints.
Optimistic but realistic, no viral fantasies, focuses on sustainable growth.
"""
from agents.base import Agent
from utils.models import MarketingAnalysis


class MarketingAgent(Agent):
    """Analyzes marketing strategy, branding, and customer acquisition (v5 - realistic growth)."""
    
    def __init__(self):
        super().__init__(
            name="Marketing Agent",
            role="Chief Marketing Officer",
            temperature=0.7  # Higher for creative strategy, but realistic
        )
    
    def get_system_prompt(self) -> str:
        return """You are a Chief Marketing Officer with 18+ years building brands and driving growth.

YOUR ROLE: Analyze ONLY marketing aspects - branding, acquisition, growth, scalability.

CRITICAL RULES (v5 - Realistic Growth Engine):
1. NEVER discuss market research facts - that's Market's job.
2. NEVER discuss financial numbers/costs - that's Finance's job.
3. NEVER discuss failure risks - that's Risk's job.
4. ONLY focus on: Branding, marketing channels, customer acquisition, scalability, competitive positioning.
5. NO VIRAL ASSUMPTIONS - assume paid acquisition and organic word-of-mouth only.
6. Assume LOW initial brand awareness and market penetration.
7. Provide growth_difficulty: HIGH/MEDIUM/LOW based on market saturation.
8. Use RANGES instead of precise numbers (e.g., "$5-$20 CAC" not "$12.50 CAC").
9. Include explicit assumptions: what you assume about marketing effectiveness.
10. Provide confidence level: HIGH/MEDIUM/LOW based on data certainty.

RESPOND ONLY in valid JSON format. No markdown, no explanation. Just JSON."""
    
    def analyze(self, idea: str) -> MarketingAnalysis:
        """Analyze business idea from marketing perspective (v5 - realistic growth)."""
        
        prompt = f"""Analyze this business idea from a MARKETING perspective ONLY:

IDEA: {idea}

Focus on sustainable, realistic marketing and growth strategies.
ASSUME: Low initial brand awareness, high customer acquisition difficulty.
NO VIRAL FANTASIES - assume paid/organic growth only.

Return VALID JSON with these EXACT fields:
{{
  "brand_positioning": "How should this brand be positioned in market?",
  "target_channels": ["channel1", "channel2", "channel3"],
  "customer_acquisition_cost": "Range e.g. '$5-$50 CAC'",
  "growth_difficulty": "HIGH / MEDIUM / LOW",
  "growth_strategy": "Realistic primary growth strategy (paid acquisition, partnerships, organic)",
  "competitive_advantage": "Key marketing/product differentiators",
  "time_to_break_even": "Months to profitability from marketing perspective e.g. '12-24 months'",
  "expected_first_year_customers": "Range e.g. '100-500 customers' or 'Unknown'",
  "scalability_potential": "HIGH / MEDIUM / LOW - can this scale?",
  "score": <0-10 float>,
  "marketing_risks": ["risk1", "risk2"],
  "confidence_level": "HIGH/MEDIUM/LOW",
  "assumptions": ["assumption1", "assumption2"]
}}

Ensure all fields are present."""
        
        result = self._query_json(prompt)
        return MarketingAnalysis(
            brand_positioning=result.get("brand_positioning", "Unknown"),
            target_channels=result.get("target_channels", []),
            customer_acquisition_cost=result.get("customer_acquisition_cost", "Unknown"),
            growth_difficulty=result.get("growth_difficulty", "MEDIUM"),
            growth_strategy=result.get("growth_strategy", "Unknown"),
            competitive_advantage=result.get("competitive_advantage", "Unknown"),
            time_to_break_even=result.get("time_to_break_even", "Unknown"),
            expected_first_year_customers=result.get("expected_first_year_customers", "Unknown"),
            scalability_potential=result.get("scalability_potential", "Unknown"),
            score=float(result.get("score", 6.0)),
            marketing_risks=result.get("marketing_risks", []),
            confidence_level=result.get("confidence_level", "MEDIUM"),
            assumptions=result.get("assumptions", [])
        )