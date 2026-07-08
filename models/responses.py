"""
Response models — structured research outputs.
"""

from typing import Any, Dict, List, Optional

from uagents import Model


class SourceCitation(Model):
    """Credible source with metadata."""

    source: str
    title: str
    url: Optional[str] = None
    retrieved_at: Optional[str] = None
    credibility: str = "high"  # high | medium | low
    excerpt: str = ""


class ResearchFinding(Model):
    """Single research finding with evidence."""

    finding: str
    confidence: float  # 0.0-1.0
    supporting_sources: List[str] = []
    category: str = "general"
    uncertainty_note: Optional[str] = None


class TrendSignal(Model):
    """Detected trend or pattern."""

    trend: str
    direction: str  # rising | stable | declining | emerging
    evidence: str
    relevance: str


class ResearchResponse(Model):
    """Primary structured research output for agentic consumption."""

    request_id: Optional[str] = None
    correlation_id: Optional[str] = None
    mode: str = "agentic"
    topic: str
    domain: str
    executive_summary: str
    key_findings: List[ResearchFinding] = []
    trend_signals: List[TrendSignal] = []
    data_summary: Dict[str, Any] = {}
    sources: List[SourceCitation] = []
    contextual_brief: str = ""
    uncertainties: List[str] = []
    economist_support: Dict[str, Any] = {}
    human_report: Optional[str] = None
    confidence: float = 0.0
    version: str = "1.0.0"


class FeedbackResponse(Model):
    """Learning loop acknowledgment."""

    feedback_id: str
    accepted: bool
    message: str
    improvement_opportunities: List[str] = []
    research_evolution_proposed: bool = False
    research_evolution_summary: Optional[str] = None