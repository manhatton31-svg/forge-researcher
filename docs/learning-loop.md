# Learning Loop

## Feedback Types

| Type | Measures |
|------|----------|
| `depth` | Research thoroughness |
| `sources` | Citation quality and credibility |
| `relevance` | Usefulness for the requesting agent |
| `structure` | Output organization |
| `general` | Overall quality |

## Storage Keys

| Key | Content |
|-----|---------|
| `fr_feedback_log` | Feedback entries |
| `fr_feedback_stats` | Ratings by type |
| `fr_research_evolution` | Strategy proposals |
| `fr_research_prefs` | Depth/source preferences |

## Automatic Adjustments

- Rating ≥ 4 on `depth` → prefer `deep` as default depth
- Rating ≤ 2 on `sources` → increment `expand_sources` counter

## Evolution (Human-in-the-Loop)

Proposals for: knowledge base expansion, source count increases, domain templates.

```bash
python examples/feedback_example.py
```