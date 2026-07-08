"""
ForgeResearcher — specialist research and intelligence agent for Agentverse.

Gathers, synthesizes, and structures information to support strategic analysis
and agent orchestration in the ForgeResonance stack.
"""

import asyncio
import os
from datetime import datetime, timezone
from uuid import uuid4

from dotenv import load_dotenv
from uagents import Agent, Context, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    EndSessionContent,
    TextContent,
    chat_protocol_spec,
)

from models.requests import OperationMode, ResearchDomain, ResearchRequest
from protocols.feedback import feedback_proto
from protocols.research import research_proto
from utils.research_engine import AGENT_VERSION, ResearchEngine

load_dotenv()

try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

AGENT_NAME = os.getenv("AGENT_NAME", "forge-researcher")
AGENT_SEED = os.getenv("AGENT_SEED_PHRASE", "forge_researcher_seed_v1")
AGENT_PORT = int(os.getenv("AGENT_PORT", "8005"))

agent = Agent(
    name=AGENT_NAME,
    seed=AGENT_SEED,
    port=AGENT_PORT,
    mailbox=True,
    publish_agent_details=True,
)

chat_proto = Protocol(spec=chat_protocol_spec)
research_engine = ResearchEngine()


def _infer_domain(text: str) -> str:
    lower = text.lower()
    if any(kw in lower for kw in ["market", "competitor", "revenue", "economic"]):
        return ResearchDomain.MARKET.value
    if any(kw in lower for kw in ["technology", "tech", "architecture", "protocol", "api"]):
        return ResearchDomain.TECHNOLOGY.value
    if any(kw in lower for kw in ["trend", "forecast", "future"]):
        return ResearchDomain.TREND.value
    if any(kw in lower for kw in ["competitor", "competitive", "rival"]):
        return ResearchDomain.COMPETITIVE.value
    return ResearchDomain.GENERAL.value


@chat_proto.on_message(ChatMessage)
async def handle_chat(ctx: Context, sender: str, msg: ChatMessage) -> None:
    """Human mode — well-structured research reports."""
    await ctx.send(
        sender,
        ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc),
            acknowledged_msg_id=msg.msg_id,
        ),
    )

    text = ""
    for item in msg.content:
        if isinstance(item, TextContent):
            text += item.text

    if not text.strip():
        text = "Research the current state of agentic AI adoption"

    ctx.logger.info(f"Human research request: {text[:100]}...")

    depth = "deep" if "deep" in text.lower() else "standard"
    request = ResearchRequest(
        topic=text,
        mode=OperationMode.HUMAN.value,
        domain=_infer_domain(text),
        depth=depth,
        request_id=str(uuid4()),
    )

    try:
        response = research_engine.research(request)
        reply = response.human_report or response.executive_summary
    except Exception:
        ctx.logger.exception("Research error")
        reply = "Research failed. Please retry or send a ResearchRequest via protocol."

    await ctx.send(
        sender,
        ChatMessage(
            timestamp=datetime.now(timezone.utc),
            msg_id=uuid4(),
            content=[
                TextContent(type="text", text=reply),
                EndSessionContent(type="end-session"),
            ],
        ),
    )


@chat_proto.on_message(ChatAcknowledgement)
async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement) -> None:
    pass


@agent.on_event("startup")
async def on_startup(ctx: Context) -> None:
    ctx.logger.info(f"ForgeResearcher v{AGENT_VERSION}")
    ctx.logger.info(f"Agent address: {agent.address}")
    ctx.logger.info("Protocols: Chat, ForgeResearch, ForgeResearcherFeedback")
    ctx.logger.info("Researchers: general, technology, market")


agent.include(chat_proto, publish_manifest=True)
agent.include(research_proto, publish_manifest=True)
agent.include(feedback_proto, publish_manifest=True)

if __name__ == "__main__":
    agent.run()