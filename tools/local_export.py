"""Local Instagram handoff only. No network access."""
import hashlib
import json
import sqlite3
from contextlib import closing
from io import BytesIO
from pathlib import Path
from uuid import uuid4
from zipfile import ZipFile
from PIL import Image
from langchain_core.runnables import RunnableConfig
from config.design_config import OUTPUT_DIR

OUTBOX = OUTPUT_DIR / "approved"
DB = OUTBOX / "history.sqlite3"


def snapshot(state):
    paths = [Path(p).resolve() for p in state["generated_images"]]
    if len(paths) != 5 or len(set(paths)) != 5:
        raise ValueError("Five distinct slide images required")
    content = state["content"]
    caption = content["caption"].strip()
    tags = content["hashtags"]
    if not caption or len(tags) != 5 or not all(t.startswith("#") for t in tags):
        raise ValueError("Caption and five hashtags required")
    meta = json.dumps(content, sort_keys=True, ensure_ascii=False).encode("utf8")
    parts = {"content.json": meta,
             "caption.txt": (caption + "\n\n" + " ".join(tags)).encode("utf8")}
    for i, path in enumerate(paths, 1):
        data = path.read_bytes()
        with Image.open(BytesIO(data)) as im:
            if im.format != "PNG" or im.size != (1080,1350):
                raise ValueError("Expected portrait PNGs")
            im.verify()
        parts[f"slide_{i:02}.png"] = data
    digest = hashlib.sha256()
    for data in parts.values():
        digest.update(hashlib.sha256(data).digest())
    return digest.hexdigest(), parts


def export_approved(state, config: RunnableConfig):
    if (state.get("last_agent") != "human_approval" or
            state.get("approval_status") != "approve" or
            state.get("review_passed") is not True or
            state.get("next_agent") != "ready_to_publish"):
        raise PermissionError("Human and AI approval required")
    thread = str(config["configurable"]["thread_id"])
    try:
        digest, parts = snapshot(state)
    except (OSError, ValueError, KeyError, SyntaxError) as exc:
        print("Export blocked:", exc)
        return {"next_agent":"manual_review","published":False}
    if digest != state.get("approval_digest"):
        print("Export blocked. Content or images changed. Request fresh approval.")
        return {"next_agent":"manual_review","published":False}
    key = hashlib.sha256((thread + digest).encode()).hexdigest()
    OUTBOX.mkdir(parents=True, exist_ok=True)
    target = OUTBOX / (key + ".zip")
    temp = OUTBOX / (uuid4().hex + ".tmp")
    try:
        with ZipFile(temp, "x") as archive:
            for name, data in parts.items():
                archive.writestr(name, data)
        with closing(sqlite3.connect(DB)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS exports (
                id TEXT PRIMARY KEY, workflow TEXT, topic TEXT, filename TEXT,
                created_utc TEXT DEFAULT CURRENT_TIMESTAMP)""")
            db.execute("INSERT OR IGNORE INTO exports(id,workflow,topic,filename) VALUES (?,?,?,?)",
                       (key, thread, state["topic"], target.name))
            temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    print("\nApproved ZIP:",target)
    return {"last_agent":"local_export", "next_agent":"exported_locally",
            "export_path":str(target), "published":False}


if __name__ == "__main__":
    if not DB.exists():
        print("No local exports yet.")
    else:
        with closing(sqlite3.connect(DB)) as db:
            for row in db.execute("SELECT created_utc,workflow,topic,filename FROM exports ORDER BY rowid DESC"):
                print(*row, sep=" | ")
