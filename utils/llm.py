"""
Groq LLM client wrapper with structured response handling.
If the `groq` package or API key is missing, a lightweight local fallback
returns safe mock JSON responses so the app can run for local testing.
"""
import os
import json
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

try:
    from groq import Groq  # type: ignore
    _GROQ_AVAILABLE = True
except Exception:
    Groq = None  # type: ignore
    _GROQ_AVAILABLE = False


STABLE_MODELS = [
    "llama-3.1-8b-instant",
    "llama-3.1-70b-versatile",
]


class GroqClient:
    """Wrapper for Groq API with error handling and model fallback."""

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError(
                "❌ Missing GROQ_API_KEY in .env file\nAdd: GROQ_API_KEY=your_api_key_here"
            )
        if not _GROQ_AVAILABLE:
            raise RuntimeError("Groq package not installed")
        self.client = Groq(api_key=api_key)
        self.model = STABLE_MODELS[0]

    def query(self, system_prompt: str, user_message: str, temperature: float = 0.7, json_mode: bool = False) -> str:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ]
        response = self.client.chat.completions.create(
            model=self.model, messages=messages, temperature=temperature, max_tokens=2048  # type: ignore
        )
        return getattr(response.choices[0].message, "content", "")

    def query_json(self, system_prompt: str, user_message: str, temperature: float = 0.3) -> dict:
        text = self.query(system_prompt, user_message, temperature)
        try:
            if "```json" in text:
                json_str = text.split("```json")[1].split("```")[0].strip()
            elif "```" in text:
                json_str = text.split("```")[1].split("```")[0].strip()
            else:
                json_str = text
            return json.loads(json_str)
        except Exception:
            return {}


# Global client instance (only created when Groq is available)
_client: Optional[GroqClient] = None


def get_client() -> GroqClient:
    global _client
    if _client is None:
        _client = GroqClient()
    return _client


def _mock_response_for_role(system_prompt: str) -> dict:
    """Return a safe, minimal mock JSON response based on the agent role.
    This keeps the UI functional when the real LLM is unavailable.
    """
    sp = system_prompt.lower()
    # Market
    if "market research" in sp or "market" in sp and "research" in sp:
        return {
            "demand_level": "Medium",
            "market_size": "$1B-$5B",
            "competition_intensity": "Medium - moderate competition",
            "target_audience": "Tech-savvy SMEs",
            "growth_potential": "Medium",
            "market_risks": ["Market consolidation", "Slow adoption"],
            "opportunities": ["Niche use-cases", "Enterprise partnerships"],
            "score": 6.0,
            "confidence_level": "MEDIUM",
            "assumptions": ["Conservative adoption", "No regulatory shocks"]
        }

    # Finance
    if "cfo" in sp or "financial" in sp or "finance" in sp:
        return {
            "startup_cost": "$100K-$500K",
            "monthly_burn_rate": "$20K-$50K",
            "break_even_months": "18-36",
            "first_year_profit_loss": "- $200K to - $50K",
            "roi_potential": "Uncertain",
            "funding_required": "$500K-$1.5M",
            "profit_margin_estimate": "10-20%",
            "financial_viability": "RISKY",
            "score": 4.5,
            "concerns": ["Revenue model unproven"],
            "confidence_level": "MEDIUM",
            "assumptions": ["Conservative revenue"]
        }

    # Risk
    if "risk manager" in sp or "risk" in sp:
        return {
            "major_risks": ["Execution risk", "Regulatory uncertainty"],
            "failure_probability": "40-60%",
            "risk_level": "MEDIUM",
            "critical_challenges": ["Scaling team", "Compliance"],
            "market_risks": ["Competitor moves"],
            "execution_risks": ["Hiring", "Tech complexity"],
            "worst_case_scenario": "Business fails to acquire customers and burns runway",
            "mitigation_difficulty": "MEDIUM",
            "score": 6.0,
            "confidence_level": "MEDIUM",
            "assumptions": ["No catastrophic events"]
        }

    # Marketing
    if "marketing" in sp or "chief marketing" in sp:
        return {
            "brand_positioning": "Value-driven B2B solution",
            "target_channels": ["LinkedIn", "Content"],
            "customer_acquisition_cost": "$20-$80",
            "growth_difficulty": "MEDIUM",
            "growth_strategy": "Paid acquisition + partnerships",
            "competitive_advantage": "Specialized features",
            "time_to_break_even": "12-24",
            "expected_first_year_customers": "100-500",
            "scalability_potential": "MEDIUM",
            "score": 6.0,
            "marketing_risks": ["High CAC"],
            "confidence_level": "MEDIUM",
            "assumptions": ["Stable ad costs"]
        }

    # CEO / synthesis
    if "ceo" in sp or "synthesize" in sp or "final decision" in sp:
        return {
            "decision": "MAYBE",
            "conflict_resolution": "Automated fallback resolution. Run with real LLM for detailed reasoning.",
            "key_strengths": ["Market interest", "Technical differentiation"],
            "key_weaknesses": ["Unit economics unclear"],
            "risk_vs_opportunity_balance": "Neutral - manageable with mitigation",
            "reasoning": "Fallback reasoning used because remote LLM is unavailable.",
            "investment_recommendation": "Insufficient data for a confident YES; consider pilot funding.",
            "red_flags": [],
            "next_steps": ["Provide GROQ_API_KEY in .env to enable full analysis"],
            "confidence_level": "LOW"
        }

    # Generic fallback
    return {"message": "LLM unavailable - running local fallback"}


def ask_llm(system_prompt: str, user_message: str, temperature: float = 0.7) -> str:
    """Text query wrapper. Uses Groq if available, otherwise returns a short fallback string."""
    if _GROQ_AVAILABLE and os.getenv("GROQ_API_KEY"):
        client = get_client()
        return client.query(system_prompt, user_message, temperature)
    # Minimal fallback
    return "[LOCAL FALLBACK] Groq not available."


def ask_llm_json(system_prompt: str, user_message: str, temperature: float = 0.3) -> dict:
    """JSON query wrapper. Uses Groq if available, otherwise returns structured mock responses."""
    if _GROQ_AVAILABLE and os.getenv("GROQ_API_KEY"):
        client = get_client()
        return client.query_json(system_prompt, user_message, temperature)
    # Return a role-based mock response to keep the app functional locally
    return _mock_response_for_role(system_prompt)
