"""
CEO Agent (v6) - VC-grade investor decision engine with strict conflict detection and hard rules.
Makes final YES/NO/MAYBE decisions based on weighted scoring and critical blocking rules.
"""
from agents.base import Agent
from utils.models import CEODecision, DecisionType, MarketAnalysis, FinanceAnalysis, RiskAnalysis, MarketingAnalysis
from utils.llm import ask_llm_json
from typing import Optional, List
import json


class CEOAgent(Agent):
    """Makes final investment decision by analyzing all agent inputs (v6 - VC-grade)."""
    
    def __init__(self):
        super().__init__(
            name="CEO Agent",
            role="CEO and Strategic Decision Maker",
            temperature=0.4  # Lower for disciplined, unemotional decision making
        )
    
    def get_system_prompt(self) -> str:
        return """You are the CEO of a Series A venture capital fund with 30+ years of deal experience.

YOUR ROLE: Synthesize all agent analysis, DETECT CONTRADICTIONS, apply risk penalties, make YES/NO/MAYBE decision.

CRITICAL HARD RULES (v6 - STRICT ENFORCEMENT):
1. Risk ≥ 8 → DECISION MUST BE NO or MAYBE ONLY (absolutely NO YES allowed)
2. Finance = NOT_VIABLE → DECISION MUST BE NO (absolute blocking rule)
3. Risk = HIGH + Finance ≤ 5 → DECISION MUST BE NO or MAYBE (no YES)
4. All agents pessimistic (avg < 4) → DECISION MUST BE NO
5. RISK PENALTY: If Risk > 7, reduce final score by 25%
6. CONFLICT DETECTION: Always identify contradictions between agent opinions

SCORING FORMULA:
- Base Score = (Market × 0.30) + (Finance × 0.40) + ((10 - Risk) × 0.20) + (Marketing × 0.10)
- IF Risk > 7: Final Score = Base Score - (Base Score × 0.25)
- ELSE: Final Score = Base Score

DECISION THRESHOLDS (with hard rules applied):
- YES: Final > 7.0 AND Finance ≠ NOT_VIABLE AND Risk < 8
- MAYBE: Final 5.0-7.0 OR Risk ≥ 7 OR Finance = RISKY
- NO: Final < 5.0 OR Finance = NOT_VIABLE OR Risk ≥ 8 OR all pessimistic

OUTPUT FORMAT (STRICT 7-POINT):
1. Conflicts Found (list contradictions)
2. Key Insights (3 main takeaways)
3. Risk vs Opportunity Balance
4. Final Decision (YES/NO/MAYBE)
5. Final Score (0-10)
6. Confidence Level
7. Investor Recommendation (1-2 lines)

RESPOND ONLY in valid JSON. No markdown, no explanation."""
    
    def analyze(
        self,
        idea: str = "",
        market: Optional[MarketAnalysis] = None,
        finance: Optional[FinanceAnalysis] = None,
        risk: Optional[RiskAnalysis] = None,
        marketing: Optional[MarketingAnalysis] = None
    ) -> CEODecision:
        """Analyze all perspectives and make final investment decision (v5)."""
        # Validate required inputs
        if not all([market, finance, risk, marketing]):
            raise ValueError("CEO Agent requires market, finance, risk, and marketing analysis")
        
        # Type guards
        assert market is not None
        assert finance is not None
        assert risk is not None
        assert marketing is not None
        
        # Calculate base weighted score
        base_score = (
            market.score * 0.30 +
            finance.score * 0.40 +  # Finance weighted heavy (harder to succeed)
            (10 - risk.score) * 0.20 +  # Invert risk score (higher risk = lower contribution)
            marketing.score * 0.10
        )
        
        # Identify contradictions (v6 - explicit format)
        contradictions = self._identify_contradictions_v6(market, finance, risk, marketing)
        
        # Apply risk penalty if Risk > 7
        final_score = self._apply_risk_penalty(base_score, risk.score)
        
        # Get conflict resolution from LLM
        prompt = self._build_analysis_prompt(
            idea, market, finance, risk, marketing,
            contradictions, base_score, final_score
        )
        
        result = ask_llm_json(self.get_system_prompt(), prompt, 0.4)
        
        # Parse decision
        decision_str = result.get("decision", "MAYBE").upper()
        if decision_str not in DecisionType.__members__:
            decision_str = "MAYBE"
        decision = DecisionType[decision_str]
        
        # Apply blocking rules (v6 - STRICT ENFORCEMENT)
        if finance.financial_viability == "NOT_VIABLE" and decision == DecisionType.YES:
            decision = DecisionType.NO
            result["decision"] = "NO"
            result["reasoning"] = "🚫 HARD RULE: Finance = NOT_VIABLE → Decision MUST be NO. " + result.get("reasoning", "")
        
        # Risk ≥ 8 → NO or MAYBE only (v6 strict rule)
        if risk.score >= 8 and decision == DecisionType.YES:
            decision = DecisionType.MAYBE
            result["decision"] = "MAYBE"
            result["reasoning"] = "🚫 HARD RULE: Risk ≥ 8 → Cannot be YES, only NO/MAYBE. Downgrading to MAYBE. " + result.get("reasoning", "")
        
        # Risk HIGH + Finance weak → NO or MAYBE (v6 strict)
        if risk.risk_level == "HIGH" and decision == DecisionType.YES and finance.score <= 5:
            decision = DecisionType.NO
            result["decision"] = "NO"
            result["reasoning"] = "🚫 HARD RULE: HIGH RISK + Weak Finance → Cannot be YES. Rejecting. " + result.get("reasoning", "")
        
        # All pessimistic → NO (v6 consensus rule)
        avg_score = (market.score + finance.score + (10-risk.score) + marketing.score) / 4
        if avg_score < 4 and decision == DecisionType.YES:
            decision = DecisionType.NO
            result["decision"] = "NO"
            result["reasoning"] = "🚫 CONSENSUS RULE: All agents pessimistic (avg < 4) → Rejecting. " + result.get("reasoning", "")
        
        return CEODecision(
            decision=decision,
            final_score=final_score,
            confidence_level=result.get("confidence_level", "MEDIUM"),
            conflicts_found=contradictions,
            conflict_resolution=result.get("conflict_resolution", "Unable to determine"),
            key_strengths=result.get("key_strengths", []),
            key_weaknesses=result.get("key_weaknesses", []),
            risk_vs_opportunity_balance=result.get("risk_vs_opportunity_balance", "Unknown"),
            reasoning=result.get("reasoning", "Unable to determine"),
            investment_recommendation=result.get("investment_recommendation", "Unable to recommend"),
            next_steps=result.get("next_steps", []),
            red_flags=result.get("red_flags", [])
        )
    
    def _identify_contradictions_v6(
        self,
        market: MarketAnalysis,
        finance: FinanceAnalysis,
        risk: RiskAnalysis,
        marketing: MarketingAnalysis
    ) -> List[str]:
        """Identify conflicting opinions between agents with explicit format (v6)."""
        contradictions = []
        
        # TYPE 1: Market Optimism vs Finance Pessimism
        if market.score >= 7 and finance.score <= 4:
            contradictions.append(
                f"⚠️ CONFLICT DETECTED - MARKET vs FINANCE:\n"
                f"  📍 Market says: 'Huge demand opportunity ({market.score}/10), {market.demand_level} demand'\n"
                f"  💰 Finance says: 'Cannot profitably scale ({finance.score}/10, {finance.financial_viability})'\n"
                f"  → RESOLUTION: Revenue model broken despite market appeal."
            )
        
        # TYPE 2: High Opportunity vs High Risk
        if market.score >= 7 and risk.score >= 7:
            contradictions.append(
                f"⚠️ CONFLICT DETECTED - OPPORTUNITY vs RISK:\n"
                f"  📍 Market says: 'Strong opportunity ({market.score}/10)'\n"
                f"  ⚠️ Risk says: 'Dangerous execution risks ({risk.score}/10, {risk.risk_level})'\n"
                f"  → RESOLUTION: Attractive but risky. Needs mitigation strategy."
            )
        
        # TYPE 3: Finance vs Marketing (contradicts on growth)
        if finance.score <= 4 and marketing.score >= 7:
            contradictions.append(
                f"⚠️ CONFLICT DETECTED - FINANCE vs MARKETING:\n"
                f"  💰 Finance says: 'Questionable profitability ({finance.score}/10)'\n"
                f"  📢 Marketing says: 'Growth is achievable ({marketing.score}/10, {marketing.growth_difficulty} difficulty)'\n"
                f"  → RESOLUTION: Growth potential exists but unit economics uncertain."
            )
        
        # TYPE 4: All pessimistic
        avg_score = (market.score + finance.score + (10-risk.score) + marketing.score) / 4
        if avg_score < 4:
            contradictions.append(
                f"⚠️ CONFLICT DETECTED - UNANIMOUS PESSIMISM:\n"
                f"  All agents converge on weakness (avg score: {avg_score:.1f}/10)\n"
                f"  → RESOLUTION: High-risk idea. Only pursue with exceptional founders."
            )
        
        # TYPE 5: Finance viability mismatch
        if finance.financial_viability == "NOT_VIABLE" and market.score >= 7:
            contradictions.append(
                f"⚠️ CONFLICT DETECTED - VIABILITY MISMATCH:\n"
                f"  📍 Market says: 'Demand exists ({market.score}/10)'\n"
                f"  💰 Finance says: 'NOT_VIABLE - revenue model broken'\n"
                f"  → RESOLUTION: Market exists but can't be monetized. REJECT."
            )
        
        # TYPE 6: Risk threshold breach (v6 new)
        if risk.score >= 8:
            contradictions.append(
                f"⚠️ HARD RULE - RISK CRITICAL:\n"
                f"  ⚠️ Risk score {risk.score}/10 exceeds tolerance (≥ 8)\n"
                f"  → RESOLUTION: Decision cannot be YES. Only NO or MAYBE allowed."
            )
        
        return contradictions if contradictions else ["✓ No major contradictions - agents align"]
    
    def _apply_risk_penalty(self, base_score: float, risk_score: float) -> float:
        """Apply risk penalty: if Risk > 7, reduce score by 25%."""
        if risk_score > 7:
            penalty = base_score * 0.25  # 25% reduction
            final_score = base_score - penalty
            return round(final_score, 1)
        return round(base_score, 1)
    
    def _build_analysis_prompt(
        self,
        idea: str,
        market: MarketAnalysis,
        finance: FinanceAnalysis,
        risk: RiskAnalysis,
        marketing: MarketingAnalysis,
        contradictions: List[str],
        base_score: float,
        final_score: float
    ) -> str:
        """Build comprehensive analysis prompt for CEO decision."""
        
        return f"""Make a final YES/NO/MAYBE investment decision on this startup idea:

IDEA: {idea}

═══════════════════════════════════════════════════════════════
MARKET ANALYSIS ({market.score}/10):
- Demand Level: {market.demand_level}
- Market Size: {market.market_size}
- Competition: {market.competition_intensity}
- Growth Potential: {market.growth_potential}
- Confidence: {market.confidence_level}
- Opportunities: {", ".join(market.opportunities[:2]) if market.opportunities else "None"}

FINANCE ANALYSIS ({finance.score}/10):
- Viability Verdict: {finance.financial_viability} ⚠️ (BLOCKING if NOT_VIABLE)
- Startup Cost: {finance.startup_cost}
- Monthly Burn: {finance.monthly_burn_rate}
- Break-even: {finance.break_even_months}
- Confidence: {finance.confidence_level}
- Key Concerns: {", ".join(finance.concerns[:2]) if finance.concerns else "None"}

RISK ANALYSIS ({risk.score}/10 = {10-risk.score:.1f} inverted):
- Risk Level: {risk.risk_level} ⚠️ (HIGH = be very cautious)
- Failure Probability: {risk.failure_probability}
- Critical Challenges: {", ".join(risk.critical_challenges[:2]) if risk.critical_challenges else "None"}
- Confidence: {risk.confidence_level}

MARKETING ANALYSIS ({marketing.score}/10):
- Growth Difficulty: {marketing.growth_difficulty}
- Brand Positioning: {marketing.brand_positioning}
- Scalability: {marketing.scalability_potential}
- Key Channels: {", ".join(marketing.target_channels[:2]) if marketing.target_channels else "None"}
- Confidence: {marketing.confidence_level}

═══════════════════════════════════════════════════════════════
SCORING CALCULATION:
- Formula: (Market × 0.30) + (Finance × 0.40) + ((10 - Risk) × 0.20) + (Marketing × 0.10)
- Base Score: {base_score:.1f}/10
- Risk Penalty Applied: {base_score - final_score:.1f} (since Risk = {risk.score:.1f} > 7)
- FINAL SCORE: {final_score:.1f}/10

CONTRADICTIONS DETECTED ({len([c for c in contradictions if '⚠️' in c])}):
{json.dumps(contradictions, indent=2)}

═══════════════════════════════════════════════════════════════
DECISION THRESHOLDS:
- YES: Final Score > 7.0 + Finance ≠ NOT_VIABLE + Risk manageable
- MAYBE: Final Score 5.0-7.0 or conditional factors
- NO: Final Score < 5.0 OR Finance = NOT_VIABLE OR unmitigable risks

═══════════════════════════════════════════════════════════════

Return VALID JSON with these EXACT fields:
{{
  "decision": "YES / NO / MAYBE",
  "conflict_resolution": "How you reconcile the contradictions above (2-3 sentences)",
  "key_strengths": ["strength1", "strength2"],
  "key_weaknesses": ["weakness1", "weakness2"],
  "risk_vs_opportunity_balance": "Assessment of risk/reward trade-off",
  "reasoning": "Your strategic investment thesis (3-5 sentences)",
  "investment_recommendation": "1-2 line investment summary",
  "red_flags": ["flag1", "flag2"],
  "next_steps": ["step1", "step2"],
  "confidence_level": "HIGH/MEDIUM/LOW"
}}

Ensure ALL fields are present. Be precise about contradictions and red flags."""
