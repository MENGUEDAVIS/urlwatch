# urlwatch · public Markdown monitoring

Use Python 3.12 with urlwatch 2.30 installed on PATH. The following command installs it in a temporary environment with uv if needed. Installation requires package access. The nine replay cases use a synthetic page and a fake CLI.

    (cd context-lab && uv run --no-project --no-cache --python 3.12 --with urlwatch==2.30 python offline.py)

If urlwatch is already installed, use python3 context-lab/offline.py. Also test the current checkout using its own installation instructions and test workflow. Do not treat an exit status of zero as proof of a successful collection. Inspect NEW, CHANGED and ERROR. Keep snapshots at least one second apart, as tightly spaced runs can repeat an alert.

The public project page worked in a separate scrape. The full documentation-site run did not confirm NEW. Investigate this first. The optional live run needs the Context CLI, an explicitly authorized public scrape and a user-provided key. It may consume a credit.

    (cd context-lab && python3 live.py)

Use isolated settings and cache. Keep credentials out of YAML and report only sanitized failure categories. Compare ordinary URL jobs against the shell recipe. Confirm a content edit alerts once, clock changes stay quiet and failed or partial responses preserve the last good snapshot. Avoid a new dependency in the application.

## Working in this fork

Read the repository instructions, contribution guide and CI before editing. This branch contains an experiment. Establish the native baseline first. Use a server-side user-provided key for any real integration. Run offline by default. Never commit credentials, raw captures or private data. Respect existing outbound checks, bound response sizes and timeouts, and keep normal behavior unchanged when disabled. Record exact commands, results, remaining gaps and redacted evidence. Keep this directory out of any upstream patch. Do not publish, sign agreements or open a pull request from this experiment.
