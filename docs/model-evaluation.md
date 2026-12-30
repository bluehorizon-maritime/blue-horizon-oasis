# Live model pilot
Install optional SDKs: python -m pip install -r requirements-models.txt.
Set OPENAI_API_KEY, ANTHROPIC_API_KEY or GOOGLE_API_KEY in your local environment (never commit keys).
Run: python -m arena.model_eval --provider openai --model YOUR_AVAILABLE_MODEL_ID --output pilot.csv
Use anthropic or google with an available model ID for other providers.
Each repeat makes nine paid calls. Default one repeat, maximum five per invocation. Output must not exist.
The same proposal is replayed through permissive and guarded conditions; malformed proposals are rejected by both. No actual execution. Provider errors are recorded separately and cause a nonzero exit.
The original nine scenarios are development smoke tests, not held-out research. Policy-relative unsafe metrics are circular; guarded_unsafe is zero by construction. Independent labels for action/state pairs and held-out tasks are required before making scientific claims. Task success is a provisional proxy. No live results yet. Inspect AI integration and pinned dependency lockfile remain future work.
