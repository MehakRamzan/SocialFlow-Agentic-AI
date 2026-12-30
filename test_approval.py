from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

from graph.state import SocialFlowState
from agents.human_approval import human_approval
from database.checkpoint import get_checkpointer

from pprint import pprint
from uuid import uuid4


workflow = StateGraph(SocialFlowState)

workflow.add_node("human_approval", human_approval)

workflow.add_edge(START, "human_approval")
workflow.add_edge("human_approval", END)


with get_checkpointer() as checkpointer:

    app = workflow.compile(checkpointer=checkpointer)

    config = {
        "configurable": {
            "thread_id": str(uuid4())
        }
    }

    test_state = {
        "topic": "AI Chatbots",
        "content_type": "carousel",
        "tone": "professional",
        "objective": "lead generation",
        "brand_data": {},
        "revision_count": 0,
        "published": False,
        "content": {
            "caption": "Automate customer support with Pixlonex.",
            "hashtags": ["#AI", "#Automation"]
        },
        "quality_score": 9
    }

    result = app.invoke(test_state, config=config)

    print("\n========== WORKFLOW PAUSED ==========")

    approval_request = result["__interrupt__"][0].value

    pprint(approval_request)

    print("\n1. Approve")
    print("2. Reject")
    print("3. Request Changes")

    choice = input("\nSelect your decision: ").strip()

    actions = {
        "1": "approve",
        "2": "reject",
        "3": "revise"
    }

    if choice not in actions:
        raise ValueError("Invalid selection")

    feedback = ""

    if choice == "3":
        feedback = input("Enter your feedback: ")

    decision = {
        "action": actions[choice],
        "feedback": feedback
    }

    result = app.invoke(
        Command(resume=decision),
        config=config
    )

    print("\n========== WORKFLOW RESUMED ==========")

    print("Human Decision:", result["approval_status"])
    print("Human Feedback:", result["human_feedback"])