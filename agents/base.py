"""
Base Agent class for all specialized agents.
Provides common functionality and role-based system prompts.
"""
from abc import ABC, abstractmethod
from utils.llm import ask_llm_json
from typing import Any
import json


class Agent(ABC):
    """Base class for all agents."""
    
    def __init__(self, name: str, role: str, temperature: float = 0.7):
        self.name = name
        self.role = role
        self.temperature = temperature
    
    def get_system_prompt(self) -> str:
        """Override this in subclasses."""
        return f"You are a {self.role}. Always think from this perspective only."
    
    @abstractmethod
    def analyze(self, *args, **kwargs) -> Any:
        """Analyze business idea and return structured output."""
        pass
    
    def _query_json(self, prompt: str) -> dict:
        """Helper to query LLM and return JSON."""
        system_prompt = self.get_system_prompt()
        return ask_llm_json(system_prompt, prompt, self.temperature)
