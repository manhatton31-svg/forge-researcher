# ForgeResearcher

Specialist research and intelligence agent for [Fetch.ai Agentverse](https://agentverse.ai). The data layer that supports strategic analysis and orchestration.

## Capabilities

- **Research & synthesis** — topics, technologies, markets, trends
- **Structured outputs** — `ResearchResponse` for agent consumption
- **Source grounding** — credible citations with uncertainty notes
- **Economist support** — targeted data for strategic analysis pipeline
- **Dual-mode** — human reports + machine-structured JSON
- **Learning loop** — improves research from feedback

## Quick Start

```bash
git clone https://github.com/manhatton31-svg/forge-researcher.git
cd forge-researcher
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python agent.py
```

## Examples

```bash
python examples/research_example.py
python examples/economist_support_example.py
python examples/feedback_example.py
```

## Agent Stack

| Agent | Port | Role |
|-------|------|------|
| Stigmergic Exponential Economist | 8002 | Strategic analysis |
| ForgeResonance Orchestrator | 8003 | Swarm coordination |
| ForgeBuilder | 8004 | Implementation |
| **ForgeResearcher** | **8005** | **Research & intelligence** |

## Documentation

- [Architecture](docs/architecture.md)
- [Research Logic](docs/research-logic.md)
- [Integration](docs/integration.md)
- [Learning Loop](docs/learning-loop.md)

## Agentverse Registration

1. Set `AGENT_SEED_PHRASE` in `.env`
2. Run `python agent.py` — note agent address
3. Connect mailbox at [agentverse.ai](https://agentverse.ai)
4. Test: *"Research the current state of multi-agent AI orchestration platforms"*
5. Publish to marketplace

## License

MIT