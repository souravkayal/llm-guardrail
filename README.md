# guardrail.ai (minimal)

This repository contains a small example using `guardrails` + `ollama`.

Quick setup (PowerShell on Windows):

1. Create a virtual environment and activate it:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install requirements:

```powershell
python -m pip install -r requirements.txt
```

3. Run the example (optional, requires `ollama` and `guardrails` configured):

```powershell
python main.py
```

4. Run tests:

```powershell
python -m pytest -q
```

If you don't have `ollama` or `guardrails` installed, the module is safe to import and
the test suite included will pass without them.
