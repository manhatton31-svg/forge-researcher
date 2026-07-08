"""
Feedback example — learning loop for research quality.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import FeedbackRequest
from utils.learning import LearningLoop


class MockStorage:
    def __init__(self):
        self._data = {}

    def has(self, key: str) -> bool:
        return key in self._data

    def get(self, key: str) -> str:
        return self._data[key]

    def set(self, key: str, value: str) -> None:
        self._data[key] = value


def main() -> None:
    print("=" * 60)
    print("RESEARCH LEARNING LOOP EXAMPLE")
    print("=" * 60)

    loop = LearningLoop(storage=MockStorage())

    r1 = loop.record_feedback(
        FeedbackRequest(
            target_request_id="res-001",
            rating=5,
            feedback_type="sources",
            comments="Well-cited, credible sources",
            source="economist",
        )
    )
    print(f"\nFeedback 1: {r1.message}")

    r2 = loop.record_feedback(
        FeedbackRequest(
            target_request_id="res-002",
            rating=2,
            feedback_type="depth",
            comments="Too shallow for strategic analysis",
            suggested_improvements=["Default to deep research for economist support"],
            source="orchestrator",
        )
    )
    print(f"Evolution proposed: {r2.research_evolution_proposed}")
    if r2.research_evolution_summary:
        print(f"  {r2.research_evolution_summary}")

    print(f"\nOpportunities: {r2.improvement_opportunities}")
    print("\n--- Stats ---")
    print(json.dumps(loop.get_stats(), indent=2))


if __name__ == "__main__":
    main()