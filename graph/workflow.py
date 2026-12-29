from tools.local_export import export_approved
from langgraph.graph import StateGraph, START, END
from graph.state import SocialFlowState
from agents.supervisor import supervisor_agent
from agents.research_agent import research_agent
from agents.writer_agent import writer_agent
from agents.review_agent import review_agent
from agents.creative_agent import creative_agent
from agents.design_agent import design_agent
from agents.human_approval import human_approval


def route_agent(state: SocialFlowState):
    destination = state["next_agent"]
    print(f"\nSupervisor selected: {destination}")
    return destination


def build_graph(checkpointer=None):
    workflow = StateGraph(SocialFlowState)
    workflow.add_node("supervisor", supervisor_agent)
    workflow.add_edge(START, "supervisor")
    workers = {
        "research": research_agent,
        "writer": writer_agent,
        "review": review_agent,
        "creative": creative_agent,
        "design": design_agent,
        "human_approval": human_approval,
    }
    for name, worker in workers.items():
        workflow.add_node(name, worker)
        workflow.add_edge(name, "supervisor")

    routes = {name: name for name in workers}
    workflow.add_node("local_export", export_approved)
    workflow.add_edge("local_export", END)
    routes.update(ready_to_publish="local_export", cancelled=END, manual_review=END)
    workflow.add_conditional_edges("supervisor", route_agent, routes)
    return workflow.compile(checkpointer=checkpointer)
