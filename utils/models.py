"""
Structured data models for agent outputs and analysis (v5).
Uses dataclasses for clean, investor-grade, serializable output.
"""
from dataclasses import dataclass, asdict
from typing import List, Optional
from enum import Enum
import json


class DecisionType(Enum):
    """CEO decision types."""
    YES = "YES"
    NO = "NO"
    MAYBE = "MAYBE"


class ConfidenceLevel(Enum):
    """Confidence levels for agent analysis."""
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class FinanceViability(Enum):
    """Financial viability verdict."""
    VIABLE = "VIABLE"
    RISKY = "RISKY"
    NOT_VIABLE = "NOT_VIABLE"


class RiskLevel(Enum):
    """Risk severity levels."""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


@dataclass
class MarketAnalysis:
    """Market agent structured output (v5 - investor grade)."""
    demand_level: str  # High/Medium/Low
    market_size: str  # Range e.g. "$5B-$10B"
    competition_intensity: str  # High/Medium/Low
    target_audience: str
    growth_potential: str  # High/Medium/Low
    market_risks: List[str]
    opportunities: List[str]
    score: float  # 0-10
    confidence_level: str  # HIGH/MEDIUM/LOW
    assumptions: List[str]  # Key assumptions used
    
    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)


@dataclass
class FinanceAnalysis:
    """Finance agent structured output (v5 - strict banker)."""
    startup_cost: str  # Range e.g. "$100K-$500K"
    monthly_burn_rate: str  # Range
    break_even_months: str  # Range
    first_year_profit_loss: str  # Range
    roi_potential: str  # Range or "Uncertain"
    funding_required: str  # Range
    profit_margin_estimate: str  # Range
    financial_viability: str  # VIABLE / RISKY / NOT_VIABLE
    score: float  # 0-10
    concerns: List[str]
    confidence_level: str  # HIGH/MEDIUM/LOW
    assumptions: List[str]  # Conservative assumptions used
    
    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)


@dataclass
class RiskAnalysis:
    """Risk agent structured output (v5 - red team failure engine)."""
    major_risks: List[str]
    failure_probability: str  # e.g. "40-60%"
    risk_level: str  # HIGH/MEDIUM/LOW
    critical_challenges: List[str]
    market_risks: List[str]
    execution_risks: List[str]
    worst_case_scenario: str
    mitigation_difficulty: str  # High/Medium/Low
    score: float  # 0-10 (HIGHER = MORE RISK)
    confidence_level: str  # HIGH/MEDIUM/LOW
    assumptions: List[str]
    
    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)


@dataclass
class MarketingAnalysis:
    """Marketing agent structured output (v5 - realistic growth)."""
    brand_positioning: str
    target_channels: List[str]
    customer_acquisition_cost: str  # Range
    growth_difficulty: str  # High/Medium/Low
    growth_strategy: str
    competitive_advantage: str
    time_to_break_even: str  # Range in months
    expected_first_year_customers: str  # Range or "Unknown"
    scalability_potential: str  # High/Medium/Low
    score: float  # 0-10
    marketing_risks: List[str]
    confidence_level: str  # HIGH/MEDIUM/LOW
    assumptions: List[str]
    
    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)


@dataclass
class CEODecision:
    """CEO final decision with conflict resolution (v5 investor-grade)."""
    decision: DecisionType
    final_score: float  # 0-10
    confidence_level: str  # HIGH/MEDIUM/LOW
    conflicts_found: List[str]  # List of detected contradictions
    conflict_resolution: str  # How CEO resolved them
    key_strengths: List[str]
    key_weaknesses: List[str]
    risk_vs_opportunity_balance: str  # Assessment
    reasoning: str  # Investment thesis
    investment_recommendation: str  # 1-2 line summary
    next_steps: List[str]
    red_flags: List[str]  # Critical concerns
    
    def to_json(self) -> str:
        return json.dumps(
            {**asdict(self), "decision": self.decision.value},
            indent=2
        )


@dataclass
class SimulationReport:
    """Complete business analysis report (v5 investor-grade)."""
    idea: str
    market: MarketAnalysis
    finance: FinanceAnalysis
    risk: RiskAnalysis
    marketing: MarketingAnalysis
    ceo_decision: CEODecision
    timestamp: str
    analysis_duration_seconds: float
    
    def to_json(self) -> str:
        return json.dumps({
            "idea": self.idea,
            "market": asdict(self.market),
            "finance": asdict(self.finance),
            "risk": asdict(self.risk),
            "marketing": asdict(self.marketing),
            "ceo_decision": {**asdict(self.ceo_decision), "decision": self.ceo_decision.decision.value},
            "timestamp": self.timestamp,
            "analysis_duration_seconds": self.analysis_duration_seconds,
        }, indent=2)

