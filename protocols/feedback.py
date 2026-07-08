"""
ForgeResearcherFeedbackProtocol — learning loop input.
"""

from uagents import Context, Protocol

from models.requests import FeedbackRequest
from models.responses import FeedbackResponse
from utils.learning import LearningLoop

feedback_proto = Protocol(name="ForgeResearcherFeedbackProtocol", version="1.0.0")


@feedback_proto.on_message(model=FeedbackRequest, replies=FeedbackResponse)
async def handle_feedback(ctx: Context, sender: str, msg: FeedbackRequest) -> None:
    ctx.logger.info(f"Feedback from {sender}: rating={msg.rating}")

    loop = LearningLoop(storage=ctx.storage)
    response = loop.record_feedback(msg)
    await ctx.send(sender, response)