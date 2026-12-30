from pathlib import Path
from langgraph.checkpoint.sqlite import SqliteSaver


def get_checkpointer():

    database_dir = Path(__file__).resolve().parent

    database_dir.mkdir(exist_ok=True)

    database_path = database_dir / "checkpoints.sqlite"

    return SqliteSaver.from_conn_string(str(database_path))