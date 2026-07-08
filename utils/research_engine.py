"""
Core research engine — routes topics to specialized researchers and assembles output.
"""

import uuid
from typing import Any, Dict, List, Optional

from models.requests import (
    EconomistSupportRequest,
    OperationMode,
    ResearchDomain,
    ResearchRequest,
)
from models.responses import ResearchResponse
from researchers import research_general, research_market, research_technology

AGENT_VERSION = "1.0.0"

DOMAIN_ROUTER = {
    ResearchDomain.GENERAL.value: research_general,
    ResearchDomain.TECHNOLOGY.value: research_technology,
    ResearchDomain.MARKET.value: research_market,
    ResearchDomain.TREND.value: research_general,
    ResearchDomain.COMPETITIVE.value: research_market,
}


class ResearchEngine:
    """Orchestrates research modules and produces structured outputs."""

    def __init__(self, storage: Optional[Any] = None):
        self.storage = storage

    def research(self, request: ResearchRequest) -> ResearchResponse:
        """Execute research and return structured response."""
        request_id = request.request_id or str(uuid.uuid4())

        researcher = DOMAIN_ROUTER.get(request.domain, research_general)
        result = researcher(
            topic=request.topic,
            focus_areas=request.focus_areas,
            depth=request.depth,
        )

        executive_summary = self._build_executive_summary(
            request.topic, result["findings"], result.get("trends", [])
        )
        contextual_brief = self._build_contextual_brief(request, result)
        uncertainties = self._identify_uncertainties(result["findings"])
        economist_support = self._build_economist_support(request.topic, result)

        confidence = self._compute_confidence(result)

        human_report = None
        if request.mode == OperationMode.HUMAN.value:
            human_report = self._format_human_report(
                request, executive_summary, result, uncertainties
            )

        return ResearchResponse(
            request_id=request_id,
            correlation_id=request.correlation_id,
            mode=request.mode,
            topic=request.topic,
            domain=request.domain,
            executive_summary=executive_summary,
            key_findings=result["findings"],
            trend_signals=result.get("trends", []),
            data_summary=result.get("data_summary", {}),
            sources=result["sources"],
            contextual_brief=contextual_brief,
            uncertainties=uncertainties,
            economist_support=economist_support,
            human_report=human_report,
            confidence=confidence,
            version=AGENT_VERSION,
        )

    def support_economist(self, request: EconomistSupportRequest) -> ResearchResponse:
        """Targeted research to support Economist strategic analysis."""
        research_req = ResearchRequest(
            topic=request.analysis_query,
            mode=request.mode,
            domain=ResearchDomain.GENERAL.value,
            depth="deep",
            focus_areas=request.data_requirements,
            correlation_id=request.correlation_id,
            request_id=str(uuid.uuid4()),
        )

        response = self.research(research_req)

        # Enrich economist_support payload
        response.economist_support = {
            "economist_request_id": request.economist_request_id,
            "grounding_citations": [
                {
                    "source": s.source,
                    "metric": s.title,
                    "value": s.excerpt,
                    "relevance": f"Supports analysis of: {request.analysis_query[:80]}",
                }
                for s in response.sources
            ],
            "key_data_points": [f.finding for f in response.key_findings[:5]],
            "trend_summary": [t.trend for t in response.trend_signals[:3]],
            "uncertainties": response.uncertainties,
            "recommended_for_pipeline": "data_grounding stage (Stage 3)",
        }

        return response

    def _build_executive_summary(self, topic: str, findings: List, trends: List) -> str:
        finding_count = len(findings)
        trend_count = len(trends)
        top = findings[0].finding[:150] if findings else "Limited data available"
        return (
            f"Research on '{topic}': {finding_count} findings from credible sources, "
            f"{trend_count} trend signals detected. Key insight: {top}"
        )

    def _build_contextual_brief(self, request: ResearchRequest, result: Dict) -> str:
        return (
            f"Domain: {request.domain} | Depth: {request.depth} | "
            f"Sources: {len(result.get('sources', []))} | "
            f"Focus: {', '.join(request.focus_areas) or 'general'} | "
            f"Context keys: {', '.join(request.context.keys()) or 'none'}"
        )

    def _identify_uncertainties(self, findings: List) -> List[str]:
        uncertainties = []
        for f in findings:
            if f.uncertainty_note:
                uncertainties.append(f.uncertainty_note)
            if f.confidence < 0.7:
                uncertainties.append(
                    f"Lower confidence ({f.confidence:.0%}) on: {f.finding[:80]}..."
                )
        if not uncertainties:
            uncertainties.append(
                "Research based on curated knowledge base; configure live APIs for real-time data"
            )
        return uncertainties[:5]

    def _build_economist_support(self, topic: str, result: Dict) -> Dict[str, Any]:
        return {
            "topic": topic,
            "citations_for_grounding": len(result.get("sources", [])),
            "findings_for_convergence": [f.finding for f in result.get("findings", [])[:3]],
            "trends_for_synthesis": [t.trend for t in result.get("trends", [])[:2]],
        }

    def _compute_confidence(self, result: Dict) -> float:
        findings = result.get("findings", [])
        if not findings:
            return 0.5
        avg = sum(f.confidence for f in findings) / len(findings)
        source_bonus = min(0.1, len(result.get("sources", [])) * 0.02)
        return min(1.0, avg + source_bonus)

    def _format_human_report(
        self,
        request: ResearchRequest,
        summary: str,
        result: Dict,
        uncertainties: List[str],
    ) -> str:
        lines = [
            f"# Research Report: {request.topic}\n",
            f"**Domain:** {request.domain} | **Depth:** {request.depth}\n",
            "## Executive Summary\n",
            summary,
            "\n## Key Findings\n",
        ]
        for i, f in enumerate(result.get("findings", [])[:8], 1):
            lines.append(f"{i}. **{f.category}** (confidence {f.confidence:.0%})")
            lines.append(f"   {f.finding}")
            if f.supporting_sources:
                lines.append(f"   *Sources: {', '.join(f.supporting_sources)}*")
            lines.append("")

        if result.get("trends"):
            lines.append("## Trend Signals\n")
            for t in result["trends"]:
                lines.append(f"- **{t.direction.upper()}**: {t.trend} ({t.evidence})")

        lines.append("\n## Sources\n")
        for s in result.get("sources", []):
            url = f" — {s.url}" if s.url else ""
            lines.append(f"- **{s.source}**: {s.title} [{s.credibility}]{url}")

        if uncertainties:
            lines.append("\n## Uncertainties & Caveats\n")
            for u in uncertainties:
                lines.append(f"- {u}")

        return "\n".join(lines)