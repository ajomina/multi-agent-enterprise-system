from langgraph.graph import StateGraph, END

from graph.state import EnterpriseState

from agents.research_agent import research_agent
from agents.analyst_agent import analyst_agent
from agents.reporting_agent import reporting_agent
from agents.review_agent import review_agent


builder = StateGraph(EnterpriseState)

builder.add_node(
    "Research",
    research_agent
)

builder.add_node(
    "Analysis",
    analyst_agent
)

builder.add_node(
    "Reporting",
    reporting_agent
)

builder.add_node(
    "Review",
    review_agent
)

builder.set_entry_point(
    "Research"
)

builder.add_edge(
    "Research",
    "Analysis"
)

builder.add_edge(
    "Analysis",
    "Reporting"
)

builder.add_edge(
    "Reporting",
    "Review"
)

builder.add_edge(
    "Review",
    END
)

workflow = builder.compile()