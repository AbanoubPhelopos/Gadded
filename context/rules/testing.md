# Verification by change

Run commands from the repository root. See the [setup guide](../../README.md) and [Makefile](../../Makefile).

| Change | Checks |
| --- | --- |
| Documentation | Run `make check-context`. Follow a task from the index to code and tests. Review English and factual accuracy. |
| Validation tool | Also run `python -m unittest discover -s scripts -p "test_*.py"`. |
| Backend or notebook | Run the linked feature tests, then `make test`. Keep provider keys unset and use disposable storage. |
| Web UI | Run `make build`. Use `make up` and `make test-render` on a disposable local instance. The render check creates an account and a run. Check interactions and layout separately in both locales. |
| Cross-layer contract | Run both application suites and check the saved response, reopening and downloads. |

Standard tests use cached inputs and fake providers. Keep live tests opt-in. [Notebook tests](../../backend/tests/integration/test_notebook.py) use a temporary workspace. Report skipped checks and distinguish historical, simulated and live evidence.

[Context index](../README.md)
