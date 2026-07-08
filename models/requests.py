"""
Request models for ForgeResearcher.
"""

from enum import Enum
from typing import Any, Dict, List, Optional

from uagents import Model


class OperationMode(str, Enum):
    HUMAN = "human"
    AGENTIC = "agentic"


class ResearchDomain(str, Enum):
    GENERAL = "general"
    TECHNOLOGY = "technology"
    MARKET = "market"
    TREND = "trend"
    COMPETITIVE = "competitive"


class ResearchRequest(Model):
    """
    Primary research request — investigate a topic and return structured output.

    Callable by ForgeResonance Orchestrator, Stigmergic Exponential Economist,
    or humans directly.
    """

    topic: str
    mode: str = OperationMode.AGENTIC.value
    domain: str = ResearchDomain.GENERAL.value
    depth: str = "standard"  # brief | standard | deep
    focus_areas: List[str] = []
    constraints: List[str] = []
    context: Dict[str, Any] = {}
    upstream_request_id: Optional[str] = None
    request_id: Optional[str] = None
    correlation_id: Optional[str] = None


class EconomistSupportRequest(Model):
    """
    Targeted research to support Economist analysis.

    Provides grounded data and context for strategic foresight pipeline.
    """

    analysis_query: str
    economist_request_id: Optional[str] = None
    data_requirements: List[str] = []
    mode: str = OperationMode.AGENTIC.value
    correlation_id: Optional[str] = None


class FeedbackRequest(Model):
    """Learning loop input for research quality feedback."""

    target_request_id: str
    rating: int  # 1-5
    feedback_type: str = "general"  # general | depth | sources | relevance | structure
    comments: str = ""
    suggested_improvements: List[str] = []
    source: str = "agent"  # human | agent
    correlation_id: Optional[str] = None