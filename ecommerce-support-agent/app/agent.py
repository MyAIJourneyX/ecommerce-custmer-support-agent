from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware, ModelCallLimitMiddleware
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

from app.config import MODEL
from app.prompts import SYSTEM_PROMPT
from app.tools import TOOLS, Customer


def build_agent():
    return create_agent(
        model=init_chat_model(MODEL),
        tools=TOOLS,
        system_prompt=SYSTEM_PROMPT,
        context_schema=Customer,
        checkpointer=InMemorySaver(),
        middleware=[
            ModelCallLimitMiddleware(run_limit=8),
            HumanInTheLoopMiddleware(interrupt_on={"refund_order": True}),
        ],
    )
