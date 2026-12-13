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
def app(src, sub, name, short):
    d = f'{out}/{sub}'; os.makedirs(d, exist_ok=True)
    s = open(src, encoding='utf8').read()
    for a, b in SCRUB:
        s = s.replace(a, b).replace(a.replace('\\t', '\t'), b.replace('\\t', '\t'))
    assert '장하리' not in s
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
app(planner, 'planner', 'MayFlower Lesson Planner', 'Lesson Planner')
app(grade, 'dashboard', 'MayFlower 성적관리', '성적관리')
icons(out)
_l = Image.open(logo).convert('RGBA'); _l = _l.crop(_l.getbbox()); _l.thumbnail((480, 480), Image.LANCZOS); _l.save(f'{out}/logo.png')
open(f'{out}/.nojekyll', 'w').write('')
open(f'{out}/index.html', 'w', encoding='utf8').write('''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>MayFlower</title><link rel="icon" href="icon-192.png">
<style>*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;font-family:Pretendard,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;color:#0B2A45;background:linear-gradient(160deg,#EAF6FD,#fff 55%,#FFF1EC)}
main{width:min(720px,92vw);padding:40px 0}img{width:150px;display:block}h1{font-size:30px;margin:18px 0 6px;letter-spacing:-.02em}p{color:#5B7187;margin:0 0 26px;line-height:1.6}
.g{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:560px){.g{grid-template-columns:1fr}}
a.c{display:block;text-decoration:none;color:inherit;background:#fff;border-radius:20px;padding:24px;box-shadow:0 10px 30px rgba(11,42,69,.08);transition:transform .15s,box-shadow .15s}a.c:hover{transform:translateY(-3px);box-shadow:0 16px 36px rgba(11,42,69,.14)}
img.i{width:56px;margin-bottom:14px}.k{font-size:11px;letter-spacing:.16em;color:#F1592A;font-weight:700}.t{font-size:21px;font-weight:700;margin:8px 0 6px}.d{font-size:14px;color:#5B7187;line-height:1.55}
ol{margin:28px 0 0;padding-left:20px;color:#5B7187;font-size:14px;line-height:1.9}b{color:#0B2A45}</style></head><body><main>
<img src="logo.png" alt="MayFlower"><h1>MayFlower</h1><p>Chrome 또는 Edge에서 열어 주세요. 기록은 학원 공유 폴더에만 저장됩니다.</p>
<div class="g"><a class="c" href="planner/"><img class="i" src="planner/icon-192.png" alt=""><div class="k">FOR TEACHERS</div><div class="t">Lesson Planner</div><div class="d">출석, 숙제, Lesson plan, Quiz와 Book Test 기록</div></a>
<a class="c" href="dashboard/"><img class="i" src="dashboard/icon-192.png" alt=""><div class="k">DASHBOARD</div><div class="t">성적관리</div><div class="d">성적, 리포트, 수업 기록 모아 보기</div></a></div>
<ol><li>위에서 쓸 앱을 엽니다.</li><li>주소창 오른쪽의 <b>설치</b> 아이콘을 누르면 바탕화면에 앱이 생깁니다.</li><li>처음 한 번 <b>MayFlower 성적관리</b> 폴더를 고르고, 권한을 물으면 <b>방문할 때마다 허용</b>을 고릅니다.</li></ol>
</main></body></html>''')
print('built', out)
