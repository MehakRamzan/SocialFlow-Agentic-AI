from tools.local_export import snapshot
import os
from pathlib import Path
from dotenv import load_dotenv
from graph.state import SocialFlowState

load_dotenv()
MAX_REVISIONS = int(os.getenv("MAX_REVISIONS", "2"))


def complete_carousel(state):
    paths = state.get("generated_images", [])
    return (
        state.get("review_passed") is True
        and bool(state.get("design_instructions"))
        and len(paths) == 5
        and len(set(paths)) == 5
        and all(Path(path).is_file() for path in paths)
    )


def supervisor_agent(state: SocialFlowState):
    print("\nSupervisor is making a decision...")
    last = state.get("last_agent")
    count = state.get("revision_count", 0)

    if last is None:
        return {"next_agent": "research"}
    if last == "research":
        return {"next_agent": "writer"}
    if last == "writer":
        return {"next_agent": "review"}
    if last == "review":
        if state["review_passed"]:
            return {"next_agent": "creative", "approval_status": "pending",
                    "design_instructions": {}, "generated_images": []}
        if count < MAX_REVISIONS:
            return {"next_agent": "writer", "revision_count": count + 1}
        return {"next_agent": "manual_review"}

    if last == "creative":
        if not state.get("design_instructions") or not state.get("review_passed"):
            return {"next_agent": "manual_review"}
        return {"next_agent": "design"}

    if last == "design":
        if not complete_carousel(state):
            return {"next_agent": "manual_review"}
        try:
            digest, _ = snapshot(state)
        except (OSError, KeyError, ValueError, SyntaxError) as exc:
            print("Cannot prepare approval:", exc)
            return {"next_agent": "manual_review"}
        return {"next_agent": "human_approval", "approval_digest": digest}

    if last == "human_approval":
        decision = state.get("approval_status")
        if decision == "approve":
            if not complete_carousel(state):
                return {"next_agent": "manual_review"}
            return {"next_agent": "ready_to_publish"}
        if decision == "reject":
            return {"next_agent": "cancelled"}
        if decision == "revise":
            feedback = state.get("human_feedback", "").strip()
            return {
                "next_agent": "writer",
                "human_revision_count": state.get("human_revision_count", 0) + 1,
                "revision_count": 0,
                "review_passed": False,
                "review_feedback": feedback,
                "quality_score": None,
                "approval_status": "pending",
                "design_instructions": {},
                "generated_images": [],
            }
    raise ValueError(f"Invalid workflow state after {last!r}")
