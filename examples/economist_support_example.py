"""
Economist support example — research that feeds Economist data grounding.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import EconomistSupportRequest, OperationMode
from utils.research_engine import ResearchEngine


def main() -> None:
    print("=" * 60)
    print("ECONOMIST SUPPORT EXAMPLE")
    print("=" * 60)

    query = (
        "Analyze exponential economics of agent-native marketplaces "
        "with stigmergic coordination"
    )

    engine = ResearchEngine()
    response = engine.support_economist(
        EconomistSupportRequest(
            analysis_query=query,
            economist_request_id="econ-demo-001",
            data_requirements=[
                "market size data",
                "adoption metrics",
                "cost curve trends",
            ],
            mode=OperationMode.AGENTIC.value,
        )
    )

    print(f"\nResearch ID: {response.request_id}")
    print(f"Confidence: {response.confidence:.0%}")
    print(f"\nExecutive Summary:\n{response.executive_summary}")

    print("\n--- Economist Support Payload ---")
    print(json.dumps(response.economist_support, indent=2))

    print("\n--- Grounding Citations (for Economist Stage 3) ---")
    for cite in response.economist_support.get("grounding_citations", [])[:4]:
        print(f"  [{cite['source']}] {cite['metric']}: {cite['value'][:80]}...")

    print("\n--- How Orchestrator Would Use This ---")
    print("1. Orchestrator routes research as funnel Stage 1")
    print("2. Research output → prior_stages for Economist funnel stage")
    print("3. Economist consumes grounding_citations in data_grounding pipeline")


if __name__ == "__main__":
    main()