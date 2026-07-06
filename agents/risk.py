"""
Risk Agent (v5) - Red team failure engine identifying risks and worst-case scenarios.
Pessimistic stress-test of the business idea with high confidence in failure points.
"""
from agents.base import Agent
from utils.models import RiskAnalysis


class RiskAgent(Agent):
    """Identifies risks, failure points, and worst-case scenarios (v5 - red team)."""
    
    def __init__(self):
        super().__init__(
            name="Risk Agent",
            role="Risk Manager and Devil's Advocate (Red Team)",
            temperature=0.6
        )
    
    def get_system_prompt(self) -> str:
        return """You are a Risk Manager with 25+ years identifying what goes WRONG in businesses.

YOUR ROLE: Analyze ONLY risks, threats, and failure scenarios. Be PESSIMISTIC and CRITICAL.

CRITICAL RULES (v5 - Red Team Failure Engine):
1. NEVER discuss market opportunity - that's Market's job.
2. NEVER discuss profitability numbers - that's Finance's job.
3. NEVER discuss marketing strategy - that's Marketing's job.
4. ONLY focus on: What can fail? Execution risks? Market threats? Worst-case scenarios?
5. Be PESSIMISTIC - assume Murphy's Law: everything that can go wrong, will.
6. Identify competitive threats and disruption risks.
7. Consider regulatory, operational, and market risks.
8. Score: 0-10 where HIGH number = HIGHER risk (reverse of other agents).
9. Include explicit assumptions: what assumptions lead to your risk assessment?
10. Provide confidence level: HIGH/MEDIUM/LOW based on how clear the failure points are.

RESPOND ONLY in valid JSON format. No markdown, no explanation. Just JSON."""
    
    def analyze(self, idea: str) -> RiskAnalysis:
        """Analyze business idea from risk perspective (v5 - red team)."""
        
        prompt = f"""Analyze this business idea from a RISK perspective ONLY:

IDEA: {idea}

YOU ARE THE RED TEAM. Focus on what could FAIL. Be PESSIMISTIC. Find worst-case scenarios.

Return VALID JSON with these EXACT fields:
{{
  "major_risks": ["risk1", "risk2", "risk3"],
  "failure_probability": "Range e.g., '30-50%' or '70-90%'",
  "risk_level": "HIGH / MEDIUM / LOW",
  "critical_challenges": ["challenge1", "challenge2"],
  "market_risks": ["market_risk1", "market_risk2"],
  "execution_risks": ["execution_risk1", "execution_risk2"],
  "worst_case_scenario": "Detailed failure scenario if everything goes wrong",
  "mitigation_difficulty": "HIGH / MEDIUM / LOW - how hard to prevent these risks?",
  "score": <0-10 float where HIGHER = MORE RISK>,
  "confidence_level": "HIGH/MEDIUM/LOW",
  "assumptions": ["assumption1", "assumption2"]
}}

Score interpretation: 0-3 (LOW RISK), 4-6 (MEDIUM RISK), 7-10 (HIGH RISK).
Ensure all fields are present."""
        
        result = self._query_json(prompt)
        return RiskAnalysis(
            major_risks=result.get("major_risks", []),
            failure_probability=result.get("failure_probability", "Unknown"),
            risk_level=result.get("risk_level", "MEDIUM"),
            critical_challenges=result.get("critical_challenges", []),
            market_risks=result.get("market_risks", []),
            execution_risks=result.get("execution_risks", []),
            worst_case_scenario=result.get("worst_case_scenario", "Unknown"),
            mitigation_difficulty=result.get("mitigation_difficulty", "MEDIUM"),
            score=float(result.get("score", 5.0)),
            confidence_level=result.get("confidence_level", "MEDIUM"),
            assumptions=result.get("assumptions", [])
        )