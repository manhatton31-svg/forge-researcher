"""
Learning loop — improve research quality from feedback.
"""

import json
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from models.requests import FeedbackRequest
from models.responses import FeedbackResponse

FEEDBACK_LOG_KEY = "fr_feedback_log"
FEEDBACK_STATS_KEY = "fr_feedback_stats"
RESEARCH_EVOLUTION_KEY = "fr_research_evolution"
RESEARCH_PREFS_KEY = "fr_research_prefs"

THRESHOLDS = {
    "depth": 3.5,
    "sources": 3.5,
    "relevance": 3.5,
    "structure": 3.0,
    "general": 3.5,
}


class LearningLoop:
    """Collects feedback and proposes research strategy improvements."""

    def __init__(self, storage: Any):
        self.storage = storage

    def record_feedback(self, feedback: FeedbackRequest) -> FeedbackResponse:
        feedback_id = str(uuid.uuid4())
        entry = {
            "id": feedback_id,
            "target_request_id": feedback.target_request_id,
            "rating": feedback.rating,
            "feedback_type": feedback.feedback_type,
            "comments": feedback.comments,
            "suggested_improvements": feedback.suggested_improvements,
            "source": feedback.source,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        log = self._get_log()
        log.append(entry)
        if len(log) > 500:
            log = log[-500:]
        self.storage.set(FEEDBACK_LOG_KEY, json.dumps(log))

        stats = self._update_stats(feedback)
        opportunities = self._identify_opportunities(stats, feedback)
        evolution = self._propose_research_evolution(opportunities, feedback)
        self._update_prefs(feedback)

        return FeedbackResponse(
            feedback_id=feedback_id,
            accepted=True,
            message="Research feedback recorded.",
            improvement_opportunities=opportunities,
            research_evolution_proposed=evolution is not None,
            research_evolution_summary=evolution,
        )

    def _get_log(self) -> List[Dict]:
        if self.storage.has(FEEDBACK_LOG_KEY):
            return json.loads(self.storage.get(FEEDBACK_LOG_KEY))
        return []

    def _update_stats(self, feedback: FeedbackRequest) -> Dict:
        stats = {}
        if self.storage.has(FEEDBACK_STATS_KEY):
            stats = json.loads(self.storage.get(FEEDBACK_STATS_KEY))
        ftype = feedback.feedback_type
        if ftype not in stats:
            stats[ftype] = {"count": 0, "total_rating": 0, "avg_rating": 0.0}
        stats[ftype]["count"] += 1
        stats[ftype]["total_rating"] += feedback.rating
        stats[ftype]["avg_rating"] = stats[ftype]["total_rating"] / stats[ftype]["count"]
        self.storage.set(FEEDBACK_STATS_KEY, json.dumps(stats))
        return stats

    def _identify_opportunities(
        self, stats: Dict, feedback: FeedbackRequest
    ) -> List[str]:
        opportunities = []
        for ftype, data in stats.items():
            threshold = THRESHOLDS.get(ftype, 3.5)
            if data["avg_rating"] < threshold:
                opportunities.append(
                    f"Improve {ftype}: avg {data['avg_rating']:.1f} < {threshold}"
                )
        if feedback.rating <= 2:
            opportunities.append(
                f"Low rating on {feedback.target_request_id}: {feedback.comments}"
            )
        opportunities.extend(feedback.suggested_improvements)
        return list(dict.fromkeys(opportunities))

    def _propose_research_evolution(
        self, opportunities: List[str], feedback: FeedbackRequest
    ) -> Optional[str]:
        if not opportunities and feedback.rating >= 4:
            return None

        proposal = {
            "proposed_at": datetime.now(timezone.utc).isoformat(),
            "trigger": f"rating {feedback.rating} on {feedback.feedback_type}",
            "opportunities": opportunities,
            "suggested_changes": [
                "Expand knowledge base with live API feeds",
                "Increase default source count for deep research",
                "Add domain-specific synthesis templates",
            ],
            "status": "pending_review",
        }

        evolutions = []
        if self.storage.has(RESEARCH_EVOLUTION_KEY):
            evolutions = json.loads(self.storage.get(RESEARCH_EVOLUTION_KEY))
        evolutions.append(proposal)
        self.storage.set(RESEARCH_EVOLUTION_KEY, json.dumps(evolutions[-20:]))

        return (
            f"Research evolution proposed ({len(opportunities)} opportunities). "
            f"Pending review. ID: {proposal['proposed_at']}"
        )

    def _update_prefs(self, feedback: FeedbackRequest) -> None:
        prefs = {}
        if self.storage.has(RESEARCH_PREFS_KEY):
            prefs = json.loads(self.storage.get(RESEARCH_PREFS_KEY))

        if feedback.feedback_type == "depth" and feedback.rating >= 4:
            prefs["default_depth"] = "deep"
        elif feedback.feedback_type == "sources" and feedback.rating <= 2:
            prefs["expand_sources"] = prefs.get("expand_sources", 0) + 1

        self.storage.set(RESEARCH_PREFS_KEY, json.dumps(prefs))

    def get_stats(self) -> Dict:
        if self.storage.has(FEEDBACK_STATS_KEY):
            return json.loads(self.storage.get(FEEDBACK_STATS_KEY))
        return {}