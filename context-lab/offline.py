import re
import time
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

root = Path(__file__).resolve().parent
sample = {
    'data': {'url': 'https://thp.io/2008/urlwatch/', 'markdown': '# Release notes\n\nStable build'},
    'meta': {'partial': False, 'truncated': False},
}
with TemporaryDirectory() as tmp:
    path = Path(tmp)
    cli = path / 'context-dev'
    cli.write_text('#!/bin/sh\ncat "$HOME/result.json"\nexit "$STATUS"\n')
    cli.chmod(0o700)
    env = dict(HOME=tmp, PATH=tmp+os.pathsep+os.environ['PATH'], CONTEXT_DEV_API_KEY='fixture-key')
    # Keep consecutive samples in distinct cache timestamp buckets.
    def run(label, data, status=0):
        time.sleep(1.1)
        (path / 'result.json').write_text(json.dumps(data))
        result = subprocess.run(['urlwatch', '--urls', str(root / 'urls.yaml'), '--cache', str(path / 'db.sqlite')],
                                cwd=root, env=dict(env, STATUS=str(status)), capture_output=True, text=True, timeout=20)
        out = result.stdout + result.stderr
        assert 'fixture-key' not in out
        expected = {'initial':'NEW','edit':'CHANGED','clock':'silent','recovery':'silent'}.get(label,'ERROR')
        events = re.findall(r'^01[.] ([A-Z]+):',out,re.M)
        assert result.returncode == 0 and events == ([] if expected == 'silent' else [expected]), (label, out[-300:])
        if label == 'edit':
            assert '+Release changed' in out
        print(label, expected, 'PASS')
        return out
    def page(clock, suffix=''):
        return dict(sample,data=dict(sample['data'],markdown=sample['data']['markdown']+'\nLast updated: '+clock+'\n'+suffix))
    run('initial',page('08:00'))
    run('clock',page('08:01'))
    run('edit',page('08:02','Release changed'))
    run('error',{},1)
    run('empty',dict(sample,data=dict(sample['data'],markdown=' ')))
    run('truncated',dict(sample,meta=dict(sample['meta'],truncated=True)))
    run('partial',dict(sample,meta=dict(sample['meta'],partial=True)))
    run('unexpected-url',dict(sample,data=dict(sample['data'],url='https://example.com/')))
    run('recovery',page('08:03','Release changed'))
