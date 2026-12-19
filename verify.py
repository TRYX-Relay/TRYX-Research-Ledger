"""Check the fallback index, build output, and anonymous publication links."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

from build import PAPERS, links

root = Path(__file__).resolve().parent


class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.urls.add(dict(attrs).get('href'))


page = Anchors()
page.feed((root / 'public/index.html').read_text())
fallback = (root / 'README.md').read_text()
archive = 'https://tryx-research-ledger.netlify.app/archive.html'
if archive not in page.urls or archive not in fallback:
    raise ValueError('Missing protected archive route')

for entry in PAPERS:
    for label, url in links(entry):
        if url not in page.urls or url not in fallback:
            raise ValueError('Missing from HTML or GitHub index: ' + url)
        if label == 'Source and verification':
            continue
        raw = url.replace('/raw/refs/heads/main/', '/main/').replace('github.com/', 'raw.githubusercontent.com/', 1).replace('/blob/main/', '/main/', 1)
        request = Request(raw, headers={'Range': 'bytes=0-255', 'User-Agent': 'TRYX-Research-Ledger'})
        with urlopen(request, timeout=25) as response:
            prefix = response.read(256)
            if not prefix or (label == 'Paper PDF' and not prefix.startswith(b'%PDF-')):
                raise ValueError('Invalid publication response: ' + url)
print(f'Verified {len(PAPERS)} public papers, {len(PAPERS)} Mathics and both navigation indexes.')
