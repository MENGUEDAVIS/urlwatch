"""Print one complete, explicitly selected public page for a urlwatch shell job."""
import json
import os
import subprocess
import sys

PAGE = 'https://thp.io/2008/urlwatch/'


def collect():
    if not os.environ.get('CONTEXT_DEV_API_KEY', '').strip():
        raise ValueError('Missing key')
    result = subprocess.run(
        ['context-dev', 'scrape', PAGE, '--main-only', '--max-age', '0',
         '--agent', '--max-credits', '1', '--timeout', '45s'],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL, check=True, timeout=55,
    )
    response = json.loads(result.stdout)
    if (response.get('error') or response['meta']['partial'] is not False
            or response['meta']['truncated'] is not False
            or response['data']['url'] != PAGE):
        raise ValueError('Incomplete response')
    markdown = response['data']['markdown']
    if not isinstance(markdown, str) or not markdown.strip():
        raise ValueError('Empty page')
    return markdown.strip()


if __name__ == '__main__':
    try:
        print(collect())
    except (OSError, subprocess.SubprocessError, ValueError, TypeError, KeyError, AttributeError):
        sys.exit('Context.dev collection failed. Check the CLI, key and response completeness.')
