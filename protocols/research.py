"""
ForgeResearchProtocol — primary research request interface.
"""

from uagents import Context, Protocol

from models.requests import EconomistSupportRequest, ResearchRequest
from models.responses import ResearchResponse
from utils.research_engine import ResearchEngine

research_proto = Protocol(name="ForgeResearchProtocol", version="1.0.0")


@research_proto.on_message(model=ResearchRequest, replies=ResearchResponse)
async def handle_research(ctx: Context, sender: str, msg: ResearchRequest) -> None:
    """Conduct research and return structured output."""
    ctx.logger.info(f"Research request from {sender}: {msg.topic[:80]}...")

    engine = ResearchEngine(storage=ctx.storage)
    response = engine.research(msg)

    ctx.storage.set(f"research_{response.request_id}", response.model_dump_json())
    await ctx.send(sender, response)


@research_proto.on_message(model=EconomistSupportRequest, replies=ResearchResponse)
async def handle_economist_support(
    ctx: Context,
    sender: str,
    msg: EconomistSupportRequest,
) -> None:
    """Targeted research to support Economist analysis."""
    ctx.logger.info(f"Economist support from {sender}: {msg.analysis_query[:60]}...")

    engine = ResearchEngine(storage=ctx.storage)
    response = engine.support_economist(msg)

    ctx.storage.set(f"research_{response.request_id}", response.model_dump_json())
    await ctx.send(sender, response)