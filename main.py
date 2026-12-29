from graph.workflow import build_graph
from graph.state import SocialFlowState
from tools.brand_loader import load_brand_data
from tools.approval_handler import handle_approval
from database.checkpoint import get_checkpointer

from pprint import pprint
from time import perf_counter
from uuid import uuid4


def main():

    print("\n========== SOCIALFLOW AI ==========")

    print("1. Create New Content")
    print("2. Resume Previous Workflow")

    choice = input("\nSelect an option: ").strip()

    with get_checkpointer() as checkpointer:

        app = build_graph(checkpointer)

        # Create new workflow
        if choice == "1":

            topic = input("Enter your topic: ").strip()

            if not topic:
                print("Topic is required.")
                return

            thread_id = str(uuid4())

            print("\nWorkflow ID:", thread_id)

            config = {
                "configurable": {
                    "thread_id": thread_id
                }
            }

            initial_state: SocialFlowState = {
                "topic": topic,
                "content_type": "carousel",
                "tone": "professional",
                "objective": "lead generation",
                "brand_data": load_brand_data(),
                "revision_count": 0,
                "human_revision_count": 0,
                "approval_status": "pending",
                "human_feedback": "",
                "published": False
            }

            start = perf_counter()

            result = app.invoke(
                initial_state,
                config=config
            )

        # Resume existing workflow
        elif choice == "2":

            thread_id = input("Enter Workflow ID: ").strip()

            config = {
                "configurable": {
                    "thread_id": thread_id
                }
            }

            saved_state = app.get_state(config)

            if not saved_state.values:
                print("Workflow not found.")
                return

            start = perf_counter()

            pending_interrupts = [
                interrupt
                for task in saved_state.tasks
                for interrupt in task.interrupts
            ]

            if pending_interrupts:

                print("\nPending human approval detected.")

                result = {
                    "__interrupt__": pending_interrupts
                }

            elif saved_state.next:

                print("\nResuming previous workflow...")

                result = app.invoke(None, config=config)

            else:

                print("\nLoading completed workflow...")

                result = saved_state.values

        else:
            print("Invalid option.")
            return

        # Handle human approval
        if result.get("__interrupt__"):

            result = handle_approval(
                app,
                config,
                result
            )

            if result is None:
                return

        end = perf_counter()

        # Final content
        print("\n========== GENERATED CONTENT ==========")

        pprint(result.get("content"))

        # Review results
        print("\n========== REVIEW RESULTS ==========")

        print("AI Approved:", result.get("review_passed"))
        print("Feedback:", result.get("review_feedback"))
        print("Quality Score:", result.get("quality_score"))

        # Final results
        print("\n========== FINAL RESULTS ==========")

        print("Workflow ID:", thread_id)
        print("Final Status:", result.get("next_agent"))

        print("AI Revisions:", result.get("revision_count", 0))

        print(
            "Human Revisions:",
            result.get("human_revision_count", 0)
        )

        print(
            "Human Decision:",
            result.get("approval_status")
        )

        print("Published:", result.get("published", False))

        print(f"Session Duration: {end - start:.2f}s")


if __name__ == "__main__":
    main()