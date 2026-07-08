# Research Logic

## Domain Routing

| Domain | Module | Focus |
|--------|--------|-------|
| `general` | `general_researcher` | Broad topic investigation |
| `technology` | `tech_researcher` | Technical approaches, architectures |
| `market` | `market_researcher` | Economics, competitors, commercial |
| `trend` | `general_researcher` | Trend signal extraction |
| `competitive` | `market_researcher` | Competitive landscape |

## Research Depth

| Depth | Max Sources | Use Case |
|-------|-------------|----------|
| `brief` | 3 | Quick context for routing decisions |
| `standard` | 5 | Default research requests |
| `deep` | 8 | Economist support, strategic analysis |

## Source Grounding

1. Search curated `AGENTIC_AGE_KNOWLEDGE` base by topic keywords
2. Score entries by keyword match + domain relevance
3. Attach credibility rating (high/medium/low)
4. Cite source, title, URL, excerpt in `SourceCitation`
5. Flag uncertainties when confidence < 70%

## Output Structure

`ResearchResponse` includes:
- `executive_summary` — one-paragraph synthesis
- `key_findings` — evidence-backed findings with confidence
- `trend_signals` — direction + evidence
- `sources` — full citation list
- `economist_support` — grounding payload for Economist Stage 3
- `uncertainties` — caveats and conflicting data notes
- `human_report` — formatted report (human mode)

## Economist Support Flow

`EconomistSupportRequest` triggers:
1. Deep research on `analysis_query`
2. Focus on `data_requirements`
3. Build `grounding_citations` array matching Economist `DataCitation` format
4. Package `key_data_points` and `trend_summary` for pipeline consumption

## Chat Domain Inference

Human messages auto-detect domain from keywords:
- market/competitor/economic → `market`
- technology/architecture/protocol → `technology`
- trend/forecast → `trend`
- Default → `general`

## Extending Research

- Add live APIs in `knowledge_base.py` (`RESEARCH_API_URL`)
- Add new researcher modules in `researchers/`
- Register in `DOMAIN_ROUTER` in `research_engine.py`
- Optional LLM synthesis via `utils/llm.py`