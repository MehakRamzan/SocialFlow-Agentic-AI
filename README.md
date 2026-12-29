# SocialFlow-Agentic-AI

**A LangGraph multi-agent workflow for Instagram carousel creation with human approval**

SocialFlow AI turns a topic and the Pixlonex brand profile into five portrait slides, a caption and five hashtags. A reviewer can request changes, save the draft, reject it or approve a local ZIP export. The application runs in a Python terminal. It does not post to Instagram.

[Repository](https://github.com/MehakRamzan/SocialFlow-Agentic-AI) · Agentic AI · Project 3

## Run on Windows

Use PowerShell and Git. The student demo used Python 3.14.6 on Windows. The project uses `typing.NotRequired`, so start with Python 3.11 or newer and check dependency compatibility.

```powershell
git clone https://github.com/MehakRamzan/SocialFlow-Agentic-AI.git
Set-Location .\SocialFlow-Agentic-AI
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

If you already have the project, start in the folder containing `main.py` and skip cloning. Using the environment's interpreter directly avoids PowerShell activation issues.

### 1. Check the graphics without a model

```powershell
.\.venv\Scripts\python.exe test_assets.py
.\.venv\Scripts\python.exe test_carousel.py
```

Open the printed preview path. The sample should have a distinctive cover and four matching inner slides. The preview is a contact sheet, not a sixth carousel slide. The renderer needs the Poppins fonts and Pixlonex logos referenced in `config/design_config.py`.

### 2. Configure one model provider

Open `config/llm.py` and check the provider selector, model name and environment variable names used by `get_llm()`. To locate the relevant lines locally, run the following command. Keep its output private if it includes credentials.

```powershell
Select-String -Path .\config\llm.py -Pattern 'getenv|environ|provider|model|base_url'
```

Create a local `.env` beside `main.py` and use the variable names from that file. Set `MAX_REVISIONS=2` for two automatic rewrites per review cycle. Pick one provider.

| Provider | Setup | Model used during development |
| --- | --- | --- |
| Groq | Configure the hosted provider, API key and model. The OpenAI-compatible base URL used in testing was `https://api.groq.com/openai/v1`. | `openai/gpt-oss-120b` |
| Ollama | Start Ollama, check `ollama list` and select an installed model. Use `ollama pull llama3.2:3b` if needed. | `llama3.2:3b` or `qwen2.5:3b` |
| Modal | Supply your own active endpoint, its served model name and authentication settings. | `socialflow-ai` was the project's deployment name. |

Groq and Modal send prompts to hosted services and may consume quota or credits. Confirm the active provider before sending brand data. Keep API keys, proxy credentials, databases and generated output out of Git. Never share a populated `.env` in a team ZIP.

### 3. Start a workflow

```powershell
.\.venv\Scripts\python.exe test_model.py
.\.venv\Scripts\python.exe test_graph.py
.\.venv\Scripts\python.exe main.py
```

The model test makes a generation request. The graph test prints the graph structure. Select **1** in the main menu and enter a topic such as *How AI automation helps small businesses save time*. Save the workflow ID and inspect the five PNGs at the paths printed by the approval prompt.

| Choice | What happens |
| --- | --- |
| 1 · Approve | Check the reviewed content and files again, then export locally if they match. |
| 2 · Reject | End with `cancelled` and skip export. Draft files remain on disk. |
| 3 · Request changes | Type feedback and finish with `/done` on its own line. The writer revises the copy, then review and design run again if the draft passes. |
| 4 · Save for later | Leave the graph paused. Restart `main.py`, select **2** and paste the same workflow ID. |

Example feedback for option 3

```text
Remove the claim that a business saves 2–3 hours daily.
Ask the reader to DM Pixlonex one task they want to automate.
/done
```

## How the supervisor works

The supervisor uses state and conditional edges. Each worker returns control to the supervisor. The labels below describe the decisions made by the supervisor.

```mermaid
flowchart TD
    S[Supervisor] -->|New topic| R[Research]
    R --> S
    S -->|Brief or revision| W[Writer]
    W --> S
    S -->|Draft| V[Review]
    V --> S
    S -->|Passed| C[Creative director]
    C --> S
    S -->|Design plan| D[Design renderer]
    D --> S
    S -->|Valid draft| H[Human approval]
    H -->|Approve, revise or reject| S
    S -->|Approved| E[Local ZIP export]
    S -->|Rejected or review limit| X[Cancelled or manual review]
```

The research step produces a model-generated brief using the supplied brand information. It does not independently verify claims. A high review score can still accompany an unsupported statement. Read the copy and check the images before approval.

## Files and recovery

| Location | Purpose |
| --- | --- |
| `main.py` and `tools/approval_handler.py` | Start, resume and collect decisions in the terminal |
| `graph/state.py`, `graph/workflow.py`, `agents/supervisor.py` | Shared state, graph construction and routing rules |
| `agents/`, `graph/content_schema.py`, `graph/design_schema.py` | Worker logic and structured model outputs |
| `data/brand.json` and `assets/` | Brand context, logos and typography |
| `database/checkpoint.py` | SQLite workflow persistence |
| `outputs/carousels/<run-folder>/` | Five draft PNGs at 1080 × 1350 pixels |
| `outputs/approved/` | Approved ZIP files and `history.sqlite3` |
| `tools/local_export.py` | Approval checks, file comparison, export and history |

A successful ZIP contains `slide_01.png` through `slide_05.png`, `content.json` and `caption.txt` with the hashtags. The final status is `exported_locally`. The flag `published=False` is expected. The internal route `ready_to_publish` leads to the local export tool.

```powershell
.\.venv\Scripts\python.exe -m tools.local_export
```

The history command lists approved exports. SQLite checkpoints store state including paths to the draft images. Keep those files and the checkpoint database in place between sessions.

## Verification checklist

- Save a workflow at the approval prompt. Restart the program and verify that the same ID brings back the same draft.
- Request a change. Confirm that new image paths appear before the next approval.
- Reject a separate draft. Verify that no ZIP is created for it.
- Approve a valid draft. Open the seven-file ZIP and compare it with the reviewed content.
- In a disposable test workflow, change one image after the approval prompt appears. Export should be blocked. Start a fresh review if the files have changed.

## Troubleshooting

- **Import error** — Use the same virtual environment for installation and execution. The graph imports `human_approval` from `agents/human_approval.py`. The separate terminal handler is `handle_approval` in `tools/approval_handler.py`.
- **Modal returns 503** — Check endpoint readiness and logs. A cold start caused delays during development. Test the provider separately before restarting a full run.
- **Manual review** — Inspect review feedback, slide numbers and the five file paths. Automatic retries stop at the configured limit. This is a terminal route, unlike a paused approval prompt.
- **No caption or missing images** — Check the writer output, font paths and logo files. Avoid editing a paused draft on disk. Request a revision through the menu instead.

## Scope

The project provides a command-line workflow and local export history. Direct Instagram posting, a web dashboard and independent source verification are outside the current implementation.
