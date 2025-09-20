import importlib


def test_import_and_run_without_guardrails():
    """Importing `main` should not raise even if guardrails/ollama are missing.

    The `run()` function when called with default args should return an object
    with an `answer` attribute containing the fallback message.
    """
    main = importlib.import_module('main')
    out = main.run()
    assert hasattr(out, 'answer')
    assert 'guardrails/ollama' in out.answer or 'not used' in out.answer
