"""
Parallel execution system for running all agents concurrently.
Uses threading for I/O-bound API calls.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from agents.market import MarketAgent
from agents.finance import FinanceAgent
from agents.risk import RiskAgent
from agents.marketing import MarketingAgent
from agents.ceo import CEOAgent
from utils.models import MarketAnalysis, FinanceAnalysis, RiskAnalysis, MarketingAnalysis, CEODecision
from typing import Tuple
import time


class ParallelExecutor:
    """Executes all agents in parallel."""
    
    @staticmethod
    def run_all_agents(idea: str, max_workers: int = 4) -> Tuple[
        MarketAnalysis,
        FinanceAnalysis,
        RiskAnalysis,
        MarketingAnalysis,
        CEODecision,
        float
    ]:
        """
        Run all agents in parallel.
        
        Args:
            idea: Business idea to analyze
            max_workers: Number of parallel threads
        
        Returns:
            Tuple of (market, finance, risk, marketing, ceo_decision)
        """
        start_time = time.time()
        
        # Run first 4 agents in parallel
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(MarketAgent().analyze, idea): "market",
                executor.submit(FinanceAgent().analyze, idea): "finance",
                executor.submit(RiskAgent().analyze, idea): "risk",
                executor.submit(MarketingAgent().analyze, idea): "marketing",
            }
            
            results = {}
            for future in as_completed(futures):
                agent_name = futures[future]
                try:
                    results[agent_name] = future.result()
                except Exception as e:
                    raise RuntimeError(f"{agent_name.title()} Agent failed: {str(e)}")
        
        # Run CEO agent with results from other agents
        ceo_agent = CEOAgent()
        ceo_decision = ceo_agent.analyze(
            idea,
            results["market"],
            results["finance"],
            results["risk"],
            results["marketing"]
        )
        
        elapsed = time.time() - start_time
        
        return results["market"], results["finance"], results["risk"], results["marketing"], ceo_decision, elapsed
