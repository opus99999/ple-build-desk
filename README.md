# build-desk-final: Antigravity CLI on Gemini 4 Neon

One agent per task, on one model. This entry is the organizers' `agy-gemini`
sample (Apache License 2.0) with a stronger model and a set of repairs. It has
no second checker and no second model.

## How it works

`serve.py` starts one headless `agy` session for each task inside the serve
container. `agy` cannot touch the serve container's shell or files. It works in
the task container through `task_mcp.py` (`shell`, `read_file`, `write_file`,
`edit_file`), and through the task's own apps, which are passed on by the relay
in `taskbridge.py`. The agent's last answer becomes the final message.

## What we changed, and why

| Change | Where | What went wrong without it |
|---|---|---|
| Gemini 4 Neon instead of Gemini 3.8 Flash | `submission.yaml` | |
| Thinking level set on every model call (`THINKING_LEVEL`, here `xhigh`) | `level_relay.py` | `agy` sends no level for a model outside its own list, so the setting never reached the model |
| `view_file` allowed, for pictures and long results that `agy` saves to a file | `serve.py` | The model could not open them |
| A tool call may take 15 minutes | `serve.py` | Long commands lost their result |
| A reply that breaks off is passed on as broken off | `level_relay.py` | A cut-off reply could pass as a finished one |
| The session is resumed after a server error, or when `agy` dies without a result | `serve.py` | A short outage ended the task |
| Ten minutes before the time limit the agent is told to finish its files (`AGY_WRAP_SEC`) | `serve.py` | Work could be cut off with nothing complete on disk |

`task_mcp.py`, `taskbridge.py` and `install.sh` are the sample's, unchanged.

## Settings

| Name | Value here | Meaning |
|---|---|---|
| `THINKING_LEVEL` | `xhigh` | Thinking level put into each model call. Without it the calls go out as `agy` makes them |
| `AGY_WRAP_SEC` | 600 (default) | Seconds before the limit at which the agent is asked to finish |
| `AGY_CONTEXT_WINDOW` | 1048576 (default) | Context size from which the point of compaction is worked out |

## Files

| File | Purpose |
|---|---|
| `submission.yaml` | Model, build script, start command, settings |
| `install.sh` | Installs `agy` 1.4.10 (checked by SHA-512) and the Python environment |
| `serve.py` | Runs and resumes `agy` for each task |
| `level_relay.py` | Local relay between `agy` and the model: thinking level, cut-off replies |
| `task_mcp.py` | Tools that act in the task container |
| `taskbridge.py` | The contest's serve protocol and the relay to the task's apps |

## Known limits

- It works with Gemini models only, because `agy` uses the native Gemini API.
- It checks its own work. It can report a limit as met by its own calculation
  when the grader's calculation says otherwise.
- A reply that breaks off is recognised by a word search in the stream. If the
  broken reply happens to contain `finishReason`, `blockReason` or `"error"` as
  ordinary text, it can still pass as finished.
