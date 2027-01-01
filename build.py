"""Generate a static deployment. Run from any directory with Python 3.10+."""
import base64,hashlib,html,json,re,shutil,sys
from pathlib import Path
from urllib.parse import urlsplit,parse_qs

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'src'
OUT=ROOT/'site'

def validate(data):
    if set(data)!={'setup','portable'}: raise ValueError('Expected installer and portable package')
    for key,name in [('setup','MiDClient-Setup.exe'),('portable','MiDClient-Windows-x64.zip')]:
        obj=data[key]
        if set(obj)!={'url','name','bytes','sha256'} or any(c.isspace() or ord(c)<32 for c in obj['url']): raise ValueError('Invalid fields')
        u=urlsplit(obj['url'])
        if (u.scheme!='https' or u.netloc!='www.dropbox.com' or u.fragment or
            not re.fullmatch('/scl/fi/[a-zA-Z0-9_-]+/'+re.escape(name),u.path) or
            not re.fullmatch(r'rlkey=[a-zA-Z0-9_-]+&st=[a-zA-Z0-9_-]+&dl=1',u.query) or
            obj['name']!=name or not re.fullmatch('[a-f0-9]{64}',obj['sha256']) or
            type(obj['bytes'])!=int or not 0<obj['bytes']<=250000000):
            raise ValueError('Invalid release entry for '+key)
    if data['setup']['bytes']==data['portable']['bytes']: raise ValueError('File sizes must differ')
    return data

def sha(text):
    return "'sha256-"+base64.b64encode(hashlib.sha256(text.encode()).digest()).decode()+"'"

def build():
    data=validate(json.loads((ROOT/'release.json').read_text()))
    OUT.mkdir(exist_ok=True)
    entries=[{k:x[k] for k in ('name','bytes','sha256')} for x in data.values()]
    css=(SRC/'style.css').read_text()
    js=(SRC/'app.js').read_text().replace('/*RELEASE_DATA*/[]',json.dumps(entries))
    policy=f"default-src 'none'; base-uri 'none'; object-src 'none'; script-src {sha(js)}; script-src-attr 'none'; style-src {sha(css)}; style-src-attr 'none'; img-src 'self'; font-src 'self'; manifest-src 'self'; connect-src 'none'; frame-src 'none'; worker-src 'none'; form-action 'none'; require-trusted-types-for 'script'; trusted-types 'none'"
    headers=(SRC/'headers').read_text().splitlines()
    headers[1]='  Content-Security-Policy: '+policy+"; frame-ancestors 'none'; upgrade-insecure-requests"
    def write(name,value): (OUT/name).write_bytes(value.encode('utf-8'))
    write('_headers','\n'.join(headers)+'\n')
    write('.nojekyll','')
    write('SHA256SUMS.txt',''.join(f"{v['sha256']}  {v['name']}\n" for v in entries))
    write('downloads.json',json.dumps({'version':'0.1.0-beta','os':'windows','arch':'x64','downloads':data},indent=2)+'\n')
    hashes=''.join(f"<h3>{v['name']}</h3><code>{v['sha256']}</code>" for v in entries)
    guide=(SRC/'guide.html').read_text()
    tokens=dict(policy=policy,script=js,style=css,hashes=hashes,guide=guide)
    for k,v in data.items():
        tokens[k]=html.escape(v['url'])
        tokens[k+'Size']=f"{v['bytes']/1048576:.1f} MiB"
    page=(SRC/'index.template').read_text()
    for k,v in tokens.items():page=page.replace('@@'+k+'@@',v)
    if '@@' in page or 'unsafe-inline' in page or 'unsafe-eval' in page: raise ValueError('Template error')
    write('index.html',page)
    write('guide.html',f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{policy}"><meta name="referrer" content="no-referrer"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MiD Client installation guide</title><style>{css}</style></head><body><article class="licenceText"><h2>MiD Client · Windows x64</h2>{guide}<a href="./">Back to downloads</a></article></body></html>''')
    write('site.webmanifest',json.dumps(dict(name='MiD Client Downloads',short_name='MiD Client',start_url='./',scope='./',display='browser',theme_color='#ace3ff',icons=[dict(src='mark.webp',sizes='144x144',type='image/webp')])))
    write('sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://midxbro.github.io/MiD/</loc></url></urlset>')
    shutil.copyfile(ROOT/'LICENSE.txt',OUT/'LICENSE.txt')
    for name in ['icon.webp','castle.webp','island.webp','space.woff','mark.webp','preview.jpg','SpaceGrotesk-OFL.txt']:
        shutil.copyfile(SRC/'assets'/name,OUT/name)
    if '--check-downloads' in sys.argv:
        import subprocess
        for entry in data.values():
            proc=subprocess.Popen(['curl','--fail','--silent','--show-error','--location','--proto','=https','--max-redirs','6','--max-time','180','--max-filesize',str(entry['bytes']),entry['url']],stdout=subprocess.PIPE)
            digest=hashlib.sha256()
            size=0
            while chunk:=proc.stdout.read(1048576):
                size+=len(chunk)
                if size>entry['bytes']:proc.kill();break
                digest.update(chunk)
            if proc.wait() or size!=entry['bytes'] or digest.hexdigest()!=entry['sha256']:
                raise SystemExit('Unavailable or changed download: '+entry['name'])
            print('Matches',entry['name'])

if __name__=='__main__':build()
