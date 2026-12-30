from pprint import pprint
from langgraph.types import Command


def read_feedback():
    print("Paste feedback. Finish with /done on its own line.")
    lines = []
    while True:
        line = input("> ")
        if line.strip() == "/done":
            return "\n".join(lines).strip()
        lines.append(line)


def handle_approval(app, config, result):
    while result.get("__interrupt__"):
        request = result["__interrupt__"][0].value
        print("\n========== HUMAN APPROVAL REQUIRED ==========")
        print("Topic:", request["topic"])
        pprint(request["content"])
        print("AI Quality Score:", request.get("quality_score"))
        print("Generated Images:")
        pprint(request.get("generated_images", []))
        print("\n1. Approve and export local ZIP (no Instagram upload)")
        print("2. Reject\n3. Request Changes\n4. Save for Later")
        choice = input("Select your decision: ").strip()
        if choice == "4":
            print("Workflow paused. Workflow ID:", config["configurable"]["thread_id"])
            return None
        actions = {"1":"approve", "2":"reject", "3":"revise"}
        if choice not in actions:
            print("Enter 1, 2, 3 or 4.")
            continue
        feedback = read_feedback() if choice == "3" else ""
        if choice == "3" and not feedback:
            print("Feedback is required.")
            continue
        decision = {"action": actions[choice], "feedback": feedback}
        result = app.invoke(Command(resume=decision), config=config)
    return result
