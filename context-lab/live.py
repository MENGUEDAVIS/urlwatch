"""One live public sample, run with urlwatch 2.30 installed."""
from pathlib import Path
import os
import subprocess
import tempfile

root = Path(__file__).resolve().parent
if not os.getenv('CONTEXT_DEV_API_KEY'):
    raise SystemExit('Set CONTEXT_DEV_API_KEY before the live test.')
with tempfile.TemporaryDirectory() as tmp:
    config = Path(tmp) / 'urls.yaml'
    config.write_text((root / 'urls.yaml').read_text())
    (Path(tmp) / 'context_watch.py').write_text(
        (root / 'context_watch.py').read_text().replace(
            'https://thp.io/2008/urlwatch/', 'https://urlwatch.readthedocs.io/en/latest/'))
    result = subprocess.run(['urlwatch', '--urls', str(config), '--cache', str(Path(tmp)/'db.sqlite')],
                            cwd=tmp, env=dict(os.environ, HOME=tmp), capture_output=True, text=True, timeout=70)
    if result.returncode or '01. NEW:' not in result.stdout or 'urlwatch' not in result.stdout.lower() or 'ERROR:' in result.stdout:
        raise SystemExit('Live sample failed. No sensitive output recorded.')
    print('PASS urlwatch 2.30 > shell job > Context.dev CLI > https://urlwatch.readthedocs.io/en/latest/ > NEW')
