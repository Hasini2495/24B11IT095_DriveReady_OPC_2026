import logging
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from agents import (
    sales,
    marketing,
    owner_approval,
    operations,
    decline
)

log = logging.getLogger("team")


# -----------------------------
# TEAM STATE
# -----------------------------

class TeamState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


# -----------------------------
# SUPERVISOR
# -----------------------------

def supervisor(state: TeamState) -> dict:

    done = state.get("done", [])
    message = state.get("message", "").lower()

    # If owner rejects the order, finish.
    if state.get("approved") is False:
        nxt = "FINISH"
        reason = "Order rejected by owner"

    # If order is already saved, finish.
    elif "operations" in done:
        nxt = "FINISH"
        reason = "Order processed successfully"

    # Owner requests go to marketing.
    elif message.startswith("owner:"):

        if "marketing" not in done:
            nxt = "marketing"
            reason = "Owner requested marketing content"
        else:
            nxt = "FINISH"
            reason = "Marketing task completed"

    # After sales, check whether an order exists.
    elif "sales" in done:

        if state.get("order"):
            nxt = "operations"
            reason = "Order requires owner approval"
        else:
            nxt = "FINISH"
            reason = "Customer query answered"

    # Normal customer messages go to sales.
    else:
        nxt = "sales"
        reason = "Customer request received"

    log.info("Supervisor -> %s (%s)", nxt, reason)

    return {"next": nxt}


# -----------------------------
# ROUTING
# -----------------------------

def route(state: TeamState) -> str:
    return state["next"]


def after_approval(state: TeamState) -> str:

    if state.get("approved") is True:
        return "operations"

    return "decline"


# -----------------------------
# BUILD LANGGRAPH
# -----------------------------

builder = StateGraph(TeamState)


# Add agents as nodes.
builder.add_node("supervisor", supervisor)
builder.add_node("sales", sales)
builder.add_node("marketing", marketing)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)


# Starting point.
builder.add_edge(START, "supervisor")


# Supervisor decides the next agent.
builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",

        # Every order must go through owner approval.
        "operations": "owner_approval",

        "FINISH": END
    }
)


# Owner approval routing.
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)


# Agents report back to supervisor.
builder.add_edge("sales", "supervisor")
builder.add_edge("marketing", "supervisor")
builder.add_edge("operations", "supervisor")
builder.add_edge("decline", "supervisor")


# Compile graph with memory checkpointing.
graph = builder.compile(
    checkpointer=InMemorySaver()
)

log.info("Campus Corner Agent Team initialized successfully")