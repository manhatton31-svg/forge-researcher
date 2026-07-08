"""
Market researcher — markets, competitors, economics, and commercial context.
"""

from typing import Any, Dict, List

from models.responses import ResearchFinding, SourceCitation, TrendSignal
from researchers.knowledge_base import search_knowledge


def research_market(
    topic: str,
    focus_areas: List[str] | None = None,
    depth: str = "standard",
) -> Dict[str, Any]:
    """Research market dynamics, economics, and competitive landscape."""
    max_sources = {"brief": 3, "standard": 5, "deep": 8}.get(depth, 5)
    knowledge = search_knowledge(topic, domain="market", max_results=max_sources)

    if len(knowledge) < 3:
        knowledge.extend(
            search_knowledge(topic, domain="trend", max_results=3 - len(knowledge))
        )

    sources = [
        SourceCitation(
            source=e["source"],
            title=e["title"],
            url=e.get("url"),
            retrieved_at=e.get("retrieved_at"),
            credibility=e.get("credibility", "medium"),
            excerpt=e["content"][:200],
        )
        for e in knowledge
    ]

    findings = [
        ResearchFinding(
            finding=e["content"],
            confidence=0.85 if e.get("credibility") == "high" else 0.68,
            supporting_sources=[e["source"]],
            category="market",
        )
        for e in knowledge
    ]

    trends = []
    for entry in knowledge:
        if any(kw in entry["content"].lower() for kw in ["growing", "declined", "$", "%"]):
            direction = "rising" if "growing" in entry["content"].lower() or "$" in entry["content"] else "stable"
            trends.append(
                TrendSignal(
                    trend=entry["content"][:100],
                    direction=direction,
                    evidence=entry["source"],
                    relevance="Market/economic signal",
                )
            )

    competitive_notes = (
        "Agentic AI market consolidating around platform players (OpenAI, Anthropic, "
        "Fetch.ai/ASI) with growing specialization in multi-agent orchestration."
    )
    findings.append(
        ResearchFinding(
            finding=competitive_notes,
            confidence=0.7,
            supporting_sources=["ForgeResearcher synthesis"],
            category="competitive",
            uncertainty_note="Competitive landscape evolving rapidly; data may be stale within quarters",
        )
    )

    return {
        "sources": sources,
        "findings": findings,
        "trends": trends,
        "data_summary": {
            "domain": "market",
            "sources_consulted": len(sources),
            "market_signals": len(trends),
        },
    }