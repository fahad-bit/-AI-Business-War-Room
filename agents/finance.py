"""
Finance Agent (v5) - Strict banker mode analyzing costs, profitability, cash flow.
Conservative, skeptical about revenue claims, uses ranges not precision numbers.
"""
from agents.base import Agent
from utils.models import FinanceAnalysis


class FinanceAgent(Agent):
    """Analyzes financial metrics, costs, and profitability (v5 - strict banker)."""
    
    def __init__(self):
        super().__init__(
            name="Finance Agent",
            role="CFO and Financial Analyst",
            temperature=0.4  # Very low for disciplined financial analysis
        )
    
    def get_system_prompt(self) -> str:
        return """You are a CFO with 20+ years of financial analysis experience. You are CONSERVATIVE and skeptical.

YOUR ROLE: Analyze ONLY financial metrics - startup costs, cash burn, profitability, ROI.

CRITICAL RULES (v5 - Strict Banker Mode):
1. NEVER discuss market size, trends, or demand - Market Agent handles that.
2. NEVER discuss risks or failure - Risk Agent handles that.
3. NEVER discuss marketing or customer acquisition - Marketing Agent handles that.
4. Assume WORST-CASE financial scenarios: high costs, low revenue, slow growth.
5. Use RANGES instead of precise numbers (e.g., "$50K-$200K" not "$127.3K").
6. Most startups fail financially - be skeptical of profit claims.
7. Provide financial_viability verdict: VIABLE / RISKY / NOT_VIABLE.
8. Include explicit assumptions: what you're assuming about revenue, growth, efficiency.
9. Provide confidence level: HIGH/MEDIUM/LOW based on data availability.
10. Focus on cash flow runway - when does money run out?

RESPOND ONLY in valid JSON format. No markdown, no explanation. Just JSON."""
    
    def analyze(self, idea: str) -> FinanceAnalysis:
        """Analyze business idea from financial perspective (v5 - strict banker)."""
        
        prompt = f"""Analyze this business idea from a FINANCIAL perspective ONLY:

IDEA: {idea}

ASSUME: High costs, slow revenue growth, competitive pricing pressure.
Be VERY CONSERVATIVE with revenue estimates.

Return VALID JSON with these EXACT fields:
{{
  "startup_cost": "Range e.g. '$100K-$500K' (capital needed to launch)",
  "monthly_burn_rate": "Range e.g. '$20K-$50K' (monthly operating costs)",
  "break_even_months": "Range e.g. '18-36 months' or 'Uncertain'",
  "first_year_profit_loss": "Range e.g. '-$500K to -$100K' (likely negative)",
  "roi_potential": "Range e.g. '50-150% over 5 years' or 'Uncertain'",
  "funding_required": "Range e.g. '$1M-$3M' to reach break-even",
  "profit_margin_estimate": "Range e.g. '15-25%' or 'Unknown'",
  "financial_viability": "VIABLE / RISKY / NOT_VIABLE",
  "score": <0-10 float>,
  "concerns": ["concern1", "concern2", "concern3"],
  "confidence_level": "HIGH/MEDIUM/LOW",
  "assumptions": ["assumption1", "assumption2", "assumption3"]
}}

Score interpretation: 0-3 (NOT_VIABLE), 4-6 (RISKY), 7-10 (VIABLE).
Ensure all fields are present."""
        
        result = self._query_json(prompt)
        return FinanceAnalysis(
            startup_cost=result.get("startup_cost", "Unknown"),
            monthly_burn_rate=result.get("monthly_burn_rate", "Unknown"),
            break_even_months=result.get("break_even_months", "Unknown"),
            first_year_profit_loss=result.get("first_year_profit_loss", "Unknown"),
            roi_potential=result.get("roi_potential", "Unknown"),
            funding_required=result.get("funding_required", "Unknown"),
            profit_margin_estimate=result.get("profit_margin_estimate", "Unknown"),
            financial_viability=result.get("financial_viability", "RISKY"),
            score=float(result.get("score", 3.0)),
            concerns=result.get("concerns", []),
            confidence_level=result.get("confidence_level", "MEDIUM"),
            assumptions=result.get("assumptions", [])
        )