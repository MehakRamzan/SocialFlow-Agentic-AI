from langgraph.types import interrupt
from graph.state import SocialFlowState


def human_approval(state: SocialFlowState):

    decision = interrupt({
        "message": "Human approval required before publishing",
        "topic": state["topic"],
        "content": state["content"],
        "quality_score": state.get("quality_score"),
        "generated_images": state.get("generated_images", []),
        "options": [
            "approve",
            "reject",
            "revise"
        ]
    })

    if not isinstance(decision, dict):
        raise ValueError("Invalid approval response")

    action = decision.get("action")
    feedback = decision.get("feedback", "").strip()

    if action not in ("approve", "reject", "revise"):
        raise ValueError("Invalid approval decision")

    if action == "revise" and not feedback:
        raise ValueError("Feedback is required for revision")

    return {
        "approval_status": action,
        "human_feedback": feedback,
        "last_agent": "human_approval"
    }