"""
General researcher — broad topic investigation and synthesis.
"""

from typing import Any, Dict, List

from models.responses import ResearchFinding, SourceCitation, TrendSignal
from researchers.knowledge_base import search_knowledge


def research_general(
    topic: str,
    focus_areas: List[str] | None = None,
    depth: str = "standard",
) -> Dict[str, Any]:
    """Conduct general research on a topic."""
    max_sources = {"brief": 3, "standard": 5, "deep": 8}.get(depth, 5)
    knowledge = search_knowledge(topic, domain="general", max_results=max_sources)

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

    findings = []
    for i, entry in enumerate(knowledge):
        findings.append(
            ResearchFinding(
                finding=entry["content"],
                confidence=0.85 if entry.get("credibility") == "high" else 0.65,
                supporting_sources=[entry["source"]],
                category=entry.get("category", "general"),
            )
        )

    if focus_areas:
        for area in focus_areas:
            area_hits = search_knowledge(area, max_results=2)
            for hit in area_hits:
                findings.append(
                    ResearchFinding(
                        finding=f"[{area}] {hit['content']}",
                        confidence=0.75,
                        supporting_sources=[hit["source"]],
                        category="focus_area",
                    )
                )

    trends = _extract_trends(topic, knowledge)

    return {
        "sources": sources,
        "findings": findings,
        "trends": trends,
        "data_summary": {
            "sources_consulted": len(sources),
            "findings_count": len(findings),
            "depth": depth,
            "focus_areas": focus_areas or [],
        },
    }


def _extract_trends(topic: str, knowledge: List[Dict]) -> List[TrendSignal]:
    """Extract trend signals from knowledge entries."""
    trends = []
    trend_keywords = {
        "growing": "rising",
        "accelerating": "rising",
        "declined": "declining",
        "emerging": "emerging",
        "reshaping": "rising",
    }

    for entry in knowledge:
        content_lower = entry["content"].lower()
        for kw, direction in trend_keywords.items():
            if kw in content_lower:
                trends.append(
                    TrendSignal(
                        trend=entry["content"][:120],
                        direction=direction,
                        evidence=entry["source"],
                        relevance=f"Related to: {topic[:60]}",
                    )
                )
                break

    if not trends and knowledge:
        trends.append(
            TrendSignal(
                trend=f"Active research area: {topic}",
                direction="emerging",
                evidence=knowledge[0]["source"],
                relevance="Limited trend data; area shows continued activity",
            )
        )

    return trends[:5]