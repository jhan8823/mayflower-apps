#!/usr/bin/env python3
"""Builds the hosted site (GitHub Pages) from the two single-file apps.
Usage: python3 make_site.py <planner.html> <grade.html> <logo.png> <outdir>
Only code goes in; no data. The apps keep reading/writing the picked OneDrive folder."""
import sys, os, re, json, hashlib, shutil
from PIL import Image
planner, grade, logo, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
ICONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons')
SCRUB = [('Lora\\tUranus O', 'Amy\\tUranus O'), ('Ruby 장하리\\tSaturn R2', 'Ruby 김하나\\tSaturn R2')]
HEAD = '''<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0F75BC"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png">
<script>if('serviceWorker' in navigator&&location.protocol==='https:'){addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));}</script>
'''
SW = '''// network first: always the newest app when online, last copy when offline
const C='mf-%s-v1';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
e.respondWith(fetch(r,{cache:'no-cache'}).then(x=>{if(x.ok){const c=x.clone();caches.open(C).then(k=>k.put(r,c));}return x;}).catch(()=>caches.match(r,{ignoreSearch:true}).then(x=>x||Response.error())));});
'''
def icons(d):
    im = Image.open(logo).convert('RGBA')
    im = im.crop(im.getbbox())
    for n in (192, 512):
        bg = Image.new('RGBA', (n, n), (255, 255, 255, 255))
        s = int(n * .86); r = min(s / im.width, s / im.height)
        t = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        bg.alpha_composite(t, ((n - t.width) // 2, (n - t.height) // 2)); bg.convert('RGB').save(f'{d}/icon-{n}.png')
def app(src, sub, name, short, rename=()):
    d = f'{out}/{sub}'; os.makedirs(d, exist_ok=True)
    s = open(src, encoding='utf8').read()
    for a, b in SCRUB:
        s = s.replace(a, b).replace(a.replace('\\t', '\t'), b.replace('\\t', '\t'))
    assert '장하리' not in s
    for x, y in rename:  # app names for the hosted copy
        assert x in s, x
        s = s.replace(x, y)
    k = s.find('const EMB_LIB=')
    if k >= 0:  # academy library list (titles, copies, loans): the master xlsx tabs are the source, keep it out of the public copy
        _, e = json.JSONDecoder().raw_decode(s, k + 14)
        s = s[:k + 14] + '{"cand":[],"have":{},"shelf":null}' + s[e:]
    i = s.lower().find('<head>'); assert i >= 0
    j = s.find('>', i) + 1; s = s[:j] + '\n' + HEAD + s[j:]
    open(f'{d}/index.html', 'w', encoding='utf8').write(s)
    json.dump({'name': name, 'short_name': short, 'start_url': './', 'scope': './', 'display': 'standalone', 'background_color': '#ffffff', 'theme_color': '#0F75BC', 'lang': 'ko',
               'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png'}, {'src': 'icon-mask-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'maskable'}, {'src': 'icon-mask-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]},
              open(f'{d}/manifest.webmanifest', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    open(f'{d}/sw.js', 'w').write(SW % sub)
    for f in ('192', '512', 'mask-192', 'mask-512'):  # app icons drawn per app (icons/<sub>.svg)
        shutil.copy(f'{ICONS}/{sub}-{f}.png', f'{d}/icon-{f}.png')
    return hashlib.md5(s.encode()).hexdigest()[:8]
app(planner, 'planner', 'Logbook', 'Logbook', [
    ('<title>MayFlower Lesson Planner</title>', '<title>Logbook</title>'),
    ('MAY FLOWER<span>Lesson Planner</span>', '<div style="display:flex;flex-direction:column;line-height:1.05;letter-spacing:0"><b style="font-size:22px;font-weight:800;color:var(--deep);letter-spacing:-.01em">Logbook</b><i style="font-style:normal;font-size:10.5px;font-weight:600;color:var(--sky);margin-top:3px;white-space:nowrap">Always Be Connecting Dots</i></div>'),
    ('<h1>Lesson Planner</h1>', '<h1>Logbook</h1>')])
app(grade, 'dashboard', 'Compass', 'Compass', [
    ('<title>MayFlower 성적·리포트</title>', '<title>Compass</title>'),
    ('<b>MayFlower</b><span class="tagline">', '<b style="font-size:22px;font-weight:800;color:#0F75BC;letter-spacing:-.01em;line-height:1.05">Compass</b><span class="tagline" style="display:block;margin-top:3px">'),
    ('<b>MayFlower 성적·리포트</b><span class="lab">', '<b>Compass</b><span class="lab">성적·리포트 · ')])
icons(out)
_l = Image.open(logo).convert('RGBA'); _l = _l.crop(_l.getbbox()); _l.thumbnail((480, 480), Image.LANCZOS); _l.save(f'{out}/logo.png')
open(f'{out}/.nojekyll', 'w').write('')
HERE = os.path.dirname(os.path.abspath(__file__))
shutil.copy(f'{HERE}/landing.html', f'{out}/index.html')  # landing page lives in landing.html
shutil.copy(f'{ICONS}/ship.png', f'{out}/ship.png')
os.makedirs(f'{out}/guide', exist_ok=True); shutil.copy(f'{HERE}/guide.html', f'{out}/guide/index.html')
shutil.copytree(f'{HERE}/projects', f'{out}/projects', dirs_exist_ok=True)  # what is being built now (projects/ page, public-safe copy)
shutil.copytree(f'{HERE}/shots', f'{out}/shots', dirs_exist_ok=True)  # screenshots with made-up names
import subprocess; subprocess.run([sys.executable, f'{HERE}/features.py', out], check=True)

print('built', out)
