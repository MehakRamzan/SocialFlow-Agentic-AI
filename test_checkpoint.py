from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver
from graph.workflow import build_graph
from tools.brand_loader import load_brand_data


Path("database").mkdir(exist_ok=True)

config = {
    "configurable": {
        "thread_id": "checkpoint_test_001"
    }
}


initial_state = {
    "topic": "Why small businesses need AI chatbots",
    "content_type": "carousel",
    "tone": "professional",
    "objective": "lead generation",
    "brand_data": load_brand_data(),
    "revision_count": 0,
    "published": False
}


with SqliteSaver.from_conn_string(
    "database/checkpoints.sqlite"
) as checkpointer:

    app = build_graph(checkpointer)

    saved_state = app.get_state(config)

    if not saved_state.values:

        print("\nStarting a new workflow...")

        app.invoke(
            initial_state,
            config=config,
            interrupt_after=["research"]
        )

        print("\nResearch completed.")
        print("Checkpoint saved in SQLite.")

    elif saved_state.next:

        print("\nPrevious workflow detected.")
        print("Resuming saved workflow...")

        result = app.invoke(None, config=config)

        print("\nFinal Status:", result["next_agent"])

    else:

        print("\nWorkflow already completed.")

    current_state = app.get_state(config)

    print("\nLast Agent:", current_state.values.get("last_agent"))
    print("Next Nodes:", current_state.next)