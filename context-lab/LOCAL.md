# Local handoff for urlwatch

Read CLOUD.md for the original prototype. The native context_url job now uses the REST API directly. See docs/source/jobs.rst and lib/urlwatch/context_dev.py. The Python 3.12 run passed 156 tests with simulated provider responses.

~~~sh
uv sync --all-extras
OMP_THREAD_LIMIT=1 uv run pytest -q
uv run ruff check lib
~~~

Use the installed checkout with isolated settings and cache, an approved public HTTPS page and CONTEXT_DEV_API_KEY in the process environment. Enable only the test job for the approved run. The REST client does not enforce a credit ceiling. Confirm budget before any paid request. Verify NEW and correct Markdown from the actual native job. A live.py CLI run alone does not validate this path. Replay content changes, partial results, failures and recovery offline. Verify the ordinary URL job maintains separate history.
