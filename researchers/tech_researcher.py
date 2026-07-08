"""
Technology researcher — technical approaches, architectures, and tooling.
"""

from typing import Any, Dict, List

from models.responses import ResearchFinding, SourceCitation
from researchers.knowledge_base import search_knowledge


TECH_SIGNALS = [
    "agent", "protocol", "uagent", "llm", "api", "architecture",
    "multi-agent", "blockchain", "ai", "automation", "inference",
]


def research_technology(
    topic: str,
    focus_areas: List[str] | None = None,
    depth: str = "standard",
) -> Dict[str, Any]:
    """Research technical approaches and technologies."""
    max_sources = {"brief": 3, "standard": 5, "deep": 8}.get(depth, 5)
    knowledge = search_knowledge(topic, domain="technology", max_results=max_sources)

    # Supplement with general if tech-specific results are thin
    if len(knowledge) < 3:
        knowledge.extend(
            search_knowledge(topic, domain="general", max_results=3 - len(knowledge))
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
            confidence=0.88 if e.get("credibility") == "high" else 0.7,
            supporting_sources=[e["source"]],
            category="technology",
        )
        for e in knowledge
    ]

    # Technical assessment
    topic_lower = topic.lower()
    tech_relevance = sum(1 for s in TECH_SIGNALS if s in topic_lower)
    technical_assessment = (
        f"Topic shows {tech_relevance} direct technology signal matches. "
        f"Primary stack alignment: uAgents, Agentverse, multi-agent protocols."
        if tech_relevance > 0
        else "Topic has indirect technology implications; broader agentic context applies."
    )

    findings.append(
        ResearchFinding(
            finding=technical_assessment,
            confidence=0.75,
            supporting_sources=["ForgeResearcher analysis"],
            category="technical_assessment",
        )
    )

    return {
        "sources": sources,
        "findings": findings,
        "trends": [],
        "data_summary": {
            "domain": "technology",
            "tech_signal_matches": tech_relevance,
            "sources_consulted": len(sources),
            "recommended_stack": ["uAgents", "Agentverse", "ForgeResonance"],
        },
    }