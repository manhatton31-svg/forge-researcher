# Integration Guide

## ForgeResonance Orchestrator

Orchestrator routes to ForgeResearcher as `generic-researcher`:

```python
from models.requests import ResearchRequest

await ctx.send(
    researcher_address,
    ResearchRequest(
        topic="Investigate agent marketplace competitors",
        domain="market",
        depth="standard",
        correlation_id=pipeline_id,
    ),
)
```

Use research output as `prior_stages` in funnel:

```python
prior_stages=[research_response.model_dump()]
```

## Stigmergic Exponential Economist

Direct economist support:

```python
from models.requests import EconomistSupportRequest

await ctx.send(
    researcher_address,
    EconomistSupportRequest(
        analysis_query="Exponential economics of agent coordination",
        economist_request_id=economist_response.request_id,
        data_requirements=["adoption metrics", "cost curves"],
    ),
)
```

Pass `economist_support.grounding_citations` to Economist `upstream_context`.

## Funnel Pattern

```
Stage 1: ForgeResearcher → research findings
Stage 2: Economist → strategic analysis (with research context)
Stage 3: ForgeBuilder → implementation
```

## Four-Agent Stack

| Agent | Port |
|-------|------|
| Economist | 8002 |
| Orchestrator | 8003 |
| Builder | 8004 |
| **Researcher** | **8005** |

## Protocols

| Protocol | Name |
|----------|------|
| Research | `ForgeResearchProtocol` |
| Feedback | `ForgeResearcherFeedbackProtocol` |
| Chat | `AgentChatProtocol` |