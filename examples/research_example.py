"""
Research example — general and domain-specific research.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import OperationMode, ResearchDomain, ResearchRequest
from utils.research_engine import ResearchEngine


def main() -> None:
    print("=" * 60)
    print("RESEARCH EXAMPLE")
    print("=" * 60)

    engine = ResearchEngine()

    # Technology research
    tech = engine.research(
        ResearchRequest(
            topic="Multi-agent orchestration platforms and uAgent adoption trends",
            mode=OperationMode.HUMAN.value,
            domain=ResearchDomain.TECHNOLOGY.value,
            depth="standard",
            focus_areas=["Agentverse", "protocol interoperability"],
        )
    )

    print(f"\n[TECHNOLOGY] {tech.topic}")
    print(f"Confidence: {tech.confidence:.0%}")
    print(f"Findings: {len(tech.key_findings)} | Sources: {len(tech.sources)}")
    print(tech.human_report[:1500] if tech.human_report else tech.executive_summary)

    # Market research
    print("\n" + "=" * 60)
    market = engine.research(
        ResearchRequest(
            topic="Agent-to-agent commerce market size and growth",
            mode=OperationMode.AGENTIC.value,
            domain=ResearchDomain.MARKET.value,
            depth="brief",
        )
    )

    print(f"\n[MARKET] Structured output:")
    print(json.dumps({
        "executive_summary": market.executive_summary,
        "findings_count": len(market.key_findings),
        "trends": [t.trend for t in market.trend_signals],
        "uncertainties": market.uncertainties,
    }, indent=2))


if __name__ == "__main__":
    main()