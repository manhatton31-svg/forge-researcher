"""Specialized research modules."""

from researchers.general_researcher import research_general
from researchers.market_researcher import research_market
from researchers.tech_researcher import research_technology

__all__ = ["research_general", "research_market", "research_technology"]