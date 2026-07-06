"""
Report generation system for creating investor-ready analysis documents.
"""
from utils.models import SimulationReport, MarketAnalysis, FinanceAnalysis, RiskAnalysis, MarketingAnalysis, CEODecision
from datetime import datetime
import json


class ReportGenerator:
    """Generates reports from simulation results."""
    
    @staticmethod
    def create_executive_summary(
        idea: str,
        market: MarketAnalysis,
        finance: FinanceAnalysis,
        risk: RiskAnalysis,
        marketing: MarketingAnalysis,
        ceo_decision: CEODecision
    ) -> str:
        """Create a brief executive summary."""
        
        summary = f"""
🚀 EXECUTIVE SUMMARY
{'='*60}

BUSINESS IDEA: {idea}

DECISION: {ceo_decision.decision.value}
Confidence: {ceo_decision.confidence_level}

CORE REASONING:
{ceo_decision.reasoning}

KEY FACTORS:
{chr(10).join(f"• {factor}" for factor in ceo_decision.key_factors)}

INVESTMENT POTENTIAL: {ceo_decision.investment_potential}

NEXT STEPS:
{chr(10).join(f"{i+1}. {step}" for i, step in enumerate(ceo_decision.next_steps))}
"""
        return summary
    
    @staticmethod
    def create_detailed_analysis(
        idea: str,
        market: MarketAnalysis,
        finance: FinanceAnalysis,
        risk: RiskAnalysis,
        marketing: MarketingAnalysis,
        ceo_decision: CEODecision
    ) -> str:
        """Create detailed analysis document."""
        
        analysis = f"""
📊 DETAILED BUSINESS ANALYSIS
{'='*60}

IDEA: {idea}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

{'='*60}
1. MARKET ANALYSIS
{'='*60}
Score: {market.score}/10

Demand Level: {market.demand_level}
Market Size: {market.market_size}
Competition: {market.competition_intensity}
Target Audience: {market.target_audience}
Growth Potential: {market.growth_potential}

Opportunities:
{chr(10).join(f"✓ {opp}" for opp in market.opportunities)}

Market Risks:
{chr(10).join(f"✗ {risk_item}" for risk_item in market.market_risks)}


{'='*60}
2. FINANCIAL ANALYSIS
{'='*60}
Score: {finance.score}/10
Viability: {finance.financial_viability}

Startup Cost: {finance.startup_cost}
Monthly Burn Rate: {finance.monthly_burn_rate}
Break-even Timeline: {finance.break_even_months}
First Year P&L: {finance.first_year_profit_loss}
ROI Potential: {finance.roi_potential}
Funding Required: {finance.funding_required}
Profit Margin: {finance.profit_margin_estimate}

Financial Concerns:
{chr(10).join(f"⚠ {concern}" for concern in finance.concerns)}


{'='*60}
3. RISK ANALYSIS
{'='*60}
Score: {risk.score}/10
Risk Level: {risk.overall_risk_level}
Probability of Failure: {risk.probability_of_failure}

Critical Challenges:
{chr(10).join(f"🔴 {challenge}" for challenge in risk.critical_challenges)}

Major Risks:
{chr(10).join(f"• {r}" for r in risk.major_risks)}

Worst Case Scenario:
{risk.worst_case_scenario}

Required Mitigations:
{chr(10).join(f"→ {mitigation}" for mitigation in risk.risk_mitigation_needed)}


{'='*60}
4. MARKETING ANALYSIS
{'='*60}
Score: {marketing.score}/10
Scalability: {marketing.scalability_potential}

Brand Positioning: {marketing.brand_positioning}
Growth Strategy: {marketing.growth_strategy}
Competitive Advantage: {marketing.competitive_advantage}
Marketing Budget: {marketing.marketing_budget}
First Year Customers: {marketing.expected_first_year_customers}

Primary Growth Channels:
{chr(10).join(f"📱 {channel}" for channel in marketing.target_channels)}

Marketing Risks:
{chr(10).join(f"⚠ {risk_item}" for risk_item in marketing.marketing_risks)}


{'='*60}
5. CEO DECISION & RECOMMENDATIONS
{'='*60}

FINAL DECISION: {ceo_decision.decision.value}
Confidence Level: {ceo_decision.confidence_level}

Strategic Reasoning:
{ceo_decision.reasoning}

Key Factors:
{chr(10).join(f"{i+1}. {factor}" for i, factor in enumerate(ceo_decision.key_factors))}

Agent Disagreements:
{chr(10).join(f"• {disagreement}" for disagreement in ceo_decision.conflicting_opinions)}

Investment Potential: {ceo_decision.investment_potential}

Recommendations:
{chr(10).join(f"{i+1}. {rec}" for i, rec in enumerate(ceo_decision.recommendations))}

Next Steps:
{chr(10).join(f"→ {step}" for step in ceo_decision.next_steps)}
"""
        return analysis
    
    @staticmethod
    def create_json_report(
        idea: str,
        market: MarketAnalysis,
        finance: FinanceAnalysis,
        risk: RiskAnalysis,
        marketing: MarketingAnalysis,
        ceo_decision: CEODecision
    ) -> str:
        """Create JSON-formatted report for programmatic use."""
        
        report = {
            "metadata": {
                "idea": idea,
                "timestamp": datetime.now().isoformat(),
                "version": "1.0"
            },
            "scores": {
                "market": market.score,
                "finance": finance.score,
                "risk": risk.score,
                "marketing": marketing.score,
                "weighted_average": (market.score * 0.25 + finance.score * 0.35 + (10 - risk.score) * 0.25 + marketing.score * 0.15)
            },
            "market": {
                "demand_level": market.demand_level,
                "market_size": market.market_size,
                "competition_intensity": market.competition_intensity,
                "target_audience": market.target_audience,
                "growth_potential": market.growth_potential,
                "opportunities": market.opportunities,
                "risks": market.market_risks,
            },
            "finance": {
                "startup_cost": finance.startup_cost,
                "monthly_burn_rate": finance.monthly_burn_rate,
                "break_even_months": finance.break_even_months,
                "first_year_pl": finance.first_year_profit_loss,
                "roi_potential": finance.roi_potential,
                "funding_required": finance.funding_required,
                "profit_margin": finance.profit_margin_estimate,
                "viability": finance.financial_viability,
                "concerns": finance.concerns,
            },
            "risk": {
                "overall_level": risk.overall_risk_level,
                "probability_of_failure": risk.probability_of_failure,
                "major_risks": risk.major_risks,
                "critical_challenges": risk.critical_challenges,
                "worst_case": risk.worst_case_scenario,
                "mitigations": risk.risk_mitigation_needed,
            },
            "marketing": {
                "brand_positioning": marketing.brand_positioning,
                "growth_channels": marketing.target_channels,
                "cac": marketing.customer_acquisition_cost,
                "strategy": marketing.growth_strategy,
                "competitive_advantage": marketing.competitive_advantage,
                "budget": marketing.marketing_budget,
                "first_year_customers": marketing.expected_first_year_customers,
                "scalability": marketing.scalability_potential,
            },
            "ceo_decision": {
                "decision": ceo_decision.decision.value,
                "confidence": ceo_decision.confidence_level,
                "reasoning": ceo_decision.reasoning,
                "key_factors": ceo_decision.key_factors,
                "conflicting_opinions": ceo_decision.conflicting_opinions,
                "investment_potential": ceo_decision.investment_potential,
                "recommendations": ceo_decision.recommendations,
                "next_steps": ceo_decision.next_steps,
            }
        }
        
        return json.dumps(report, indent=2)
