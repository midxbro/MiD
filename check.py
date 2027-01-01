"""Offline release checks for the generated site and GitHub README."""
import copy
import json
import re
import subprocess
from html.parser import HTMLParser
from build import ROOT, OUT, validate, sha

if not __debug__:
    raise RuntimeError("Run without Python optimization")

data = validate(json.loads((ROOT/'release.json').read_text()))
readme = (ROOT/'README.md').read_text()
headers = (OUT/'_headers').read_text()
expected = set('index.html guide.html .nojekyll _headers LICENSE.txt SHA256SUMS.txt downloads.json site.webmanifest sitemap.xml icon.webp castle.webp island.webp space.woff mark.webp preview.jpg SpaceGrotesk-OFL.txt'.split())
assert {p.name for p in OUT.iterdir()} == expected
assert all(p.is_file() and not p.is_symlink() for p in OUT.iterdir())
assert json.loads((OUT/'downloads.json').read_text())['downloads'] == data
assert (OUT/'LICENSE.txt').read_bytes() == (ROOT/'LICENSE.txt').read_bytes()
assert (OUT/'SHA256SUMS.txt').read_text() == ''.join(
    f"{d['sha256']}  {d['name']}\n" for d in data.values())
for ref in re.findall(r'(?:src="|\]\()\./([^)"\s]+)', readme):
    assert (ROOT/ref).is_file(), ref
for key, value in [('url',data['setup']['url'][:-1]+'0'),
                   ('url',data['setup']['url'].replace('www.dropbox.com','example.org')),
                   ('sha256','xyz'),('bytes',-1),('bytes',250000001)]:
    bad = copy.deepcopy(data)
    bad['setup'][key] = value
    try:
        validate(bad)
    except ValueError:
        continue
    raise AssertionError(key)

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
        self.policy = ''
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        assert not any(k.startswith('on') or k=='style' for k in a), tag
        assert tag not in ('iframe','object','embed','base')
        if 'id' in a:
            assert a['id'] not in self.ids, a['id']
            self.ids[a['id']] = a
        if a.get('http-equiv') == 'Content-Security-Policy':
            self.policy = a['content']
        for k in ('href','src'):
            if k not in a:
                continue
            ref = a[k]
            if ref.startswith('#'):
                continue
            if ref.startswith('https://'):
                assert tag in ('a','link')
                assert ref.startswith(('https://github.com/midxbro/MiD','https://midxbro.github.io/MiD/')) or ref in [d['url'] for d in data.values()]
            else:
                assert ref=='./' or ref in expected, ref

for name in ['guide.html','index.html']:
    html = (OUT/name).read_text()
    page = Page()
    page.feed(html)
    page.close()
    assert page.policy and page.policy+"; frame-ancestors 'none'" in headers
    for term in ["default-src 'none'", "connect-src 'none'", "base-uri 'none'", "form-action 'none'"]:
        assert term in page.policy
    assert 'unsafe-' not in page.policy
    css, = re.findall(r'<style>(.*?)</style>',html,re.S)
    assert 'style-src '+sha(css) in page.policy
    for ref in re.findall(r'url\((.*?)\)',css):
        assert ref in expected
    if name=='index.html':
        js, = re.findall(r'<script>(.*?)</script>',html,re.S)
        assert 'script-src '+sha(js) in page.policy
        subprocess.run(['node','--check','-'],input=js,text=True,check=True)
        for key,d in data.items():
            assert page.ids[key]['href']==d['url'] and d['url'] in readme
            assert d['sha256'] in js and f"{d['bytes']/1048576:.1f} MiB" in readme
        for key in ('checker','verify','file','licence','mode','instructions','help','readLicence'):
            assert key in page.ids
print('OK: download links, manifest, checksums, README, CSP, script syntax, assets and negative cases')
