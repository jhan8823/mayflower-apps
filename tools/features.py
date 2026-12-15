#!/usr/bin/env python3
"""Writes the two manual pages (Logbook, Compass). Screenshots in shots/ use made-up names and scores."""
import sys, os
out = sys.argv[1]
CSS = '''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:20px}
body{margin:0;font-family:"Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;color:#0B2A45;background:#F4F9FD;-webkit-font-smoothing:antialiased;line-height:1.75}
.hero{color:#fff;background:radial-gradient(900px 420px at 80% -20%,#2B8FD6 0,rgba(43,143,214,0) 60%),linear-gradient(165deg,#0A2038,#0F3D6B 60%,#0F75BC);padding:24px 0 40px}
.wrap{width:min(1180px,92vw);margin:0 auto}
.top{display:flex;align-items:center;gap:12px;font-weight:700}.top img{width:44px;height:44px;border-radius:12px;background:#fff;padding:4px}.top a{color:#fff;text-decoration:none;opacity:.9}
.top .r{margin-left:auto;display:flex;gap:8px;flex-wrap:wrap}.top .r a{font-size:14px;padding:9px 16px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25)}
.hh{display:flex;align-items:center;gap:24px;margin-top:36px}.hh img{width:92px;height:92px;border-radius:22px;background:#fff;box-shadow:0 18px 40px rgba(4,20,40,.45)}
.k{font-size:12px;letter-spacing:.22em;font-weight:700;color:#FF9A73}
h1{font-size:clamp(30px,4.4vw,46px);letter-spacing:-.03em;line-height:1.15;margin:4px 0 8px;font-weight:800}
.lead{color:#CFE6F6;font-size:16.5px;margin:0;max-width:44em}
.btn{display:inline-flex;align-items:center;gap:8px;padding:11px 20px;border-radius:12px;font-weight:700;text-decoration:none;font-size:15px;background:#F1592A;color:#fff;box-shadow:0 10px 24px rgba(241,89,42,.35);margin-top:20px}
.lay{display:grid;grid-template-columns:250px minmax(0,1fr);gap:44px;align-items:start;padding:34px 0 60px}
nav.toc{position:sticky;top:18px;max-height:calc(100vh - 36px);overflow:auto;background:#fff;border-radius:18px;padding:18px 14px;box-shadow:0 10px 30px rgba(11,42,69,.08)}
nav.toc .t{font-size:12px;letter-spacing:.16em;font-weight:800;color:#7B8FA3;padding:0 10px 8px}
nav.toc a{display:flex;gap:10px;text-decoration:none;color:#33495E;font-size:14.5px;font-weight:600;padding:7px 10px;border-radius:10px;line-height:1.4}
nav.toc a:hover,nav.toc a.on{background:#EAF6FD;color:#0F75BC}nav.toc a b{color:#F1592A;font-variant-numeric:tabular-nums;min-width:1.5em}
main section{padding:0 0 54px;margin:0 0 54px;border-bottom:1px solid #DCE8F1}main section:last-of-type{border:0}
.cn{font-size:13px;font-weight:800;letter-spacing:.16em;color:#F1592A}
h2{font-size:30px;letter-spacing:-.025em;margin:2px 0 10px;line-height:1.3}
h3{font-size:19.5px;margin:34px 0 8px;letter-spacing:-.01em;padding-left:12px;position:relative}h3:before{content:"";position:absolute;left:0;top:.35em;bottom:.35em;width:4px;border-radius:2px;background:#29A8E0}
p{margin:0 0 12px;color:#33495E;font-size:16px}.intro{font-size:17px;color:#4A6076}
b{color:#0B2A45}main a{color:#0F75BC;font-weight:600}.tag{display:inline-block;font-size:13.5px;font-weight:700;padding:1px 9px;border-radius:8px;background:#EAF6FD;color:#0F75BC;white-space:nowrap;line-height:1.7}
ol.st{list-style:none;counter-reset:s;margin:10px 0 16px;padding:0}ol.st>li{counter-increment:s;position:relative;padding:9px 0 9px 44px;font-size:16px;color:#33495E;border-bottom:1px dashed #DCE8F1}ol.st>li:last-child{border:0}
ol.st>li:before{content:counter(s);position:absolute;left:0;top:9px;width:28px;height:28px;border-radius:50%;background:#0F75BC;color:#fff;font-weight:800;font-size:14px;display:grid;place-items:center}
ul.bl{margin:6px 0 14px;padding:0 0 0 20px;color:#33495E}ul.bl li{padding:3px 0;font-size:15.5px}
table{width:100%;border-collapse:collapse;margin:10px 0 18px;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px #E1ECF4;font-size:15px}
th{width:27%;text-align:left;vertical-align:top;padding:11px 14px;background:#F2F8FC;color:#0B2A45;font-weight:700;border-bottom:1px solid #E1ECF4}td{padding:11px 14px;color:#33495E;border-bottom:1px solid #E1ECF4}tr:last-child th,tr:last-child td{border-bottom:0}
.note,.warn{border-radius:14px;padding:13px 16px 13px 46px;margin:14px 0;position:relative;font-size:15.5px;color:#33495E}
.note{background:#EAF6FD}.warn{background:#FFF0EA}
.note:before,.warn:before{position:absolute;left:14px;top:13px;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:13px;color:#fff}
.note:before{content:"i";background:#29A8E0}.warn:before{content:"!";background:#F1592A}
figure{margin:18px 0 22px}.sh{display:block;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 18px 44px rgba(11,42,69,.14),0 0 0 1px rgba(11,42,69,.07)}
.sh i{display:flex;gap:6px;padding:9px 12px;background:#EEF4F9}.sh i s{width:9px;height:9px;border-radius:50%;background:#C9D6E2}.sh img{display:block;width:100%}
figcaption{font-size:13.5px;color:#7B8FA3;margin-top:8px;text-align:center}
dl.faq{margin:8px 0}dl.faq dt{font-weight:700;margin-top:14px;color:#0B2A45}dl.faq dt:before{content:"Q. ";color:#F1592A}dl.faq dd{margin:4px 0 0;color:#33495E;font-size:15.5px}
kbd{font:600 13px ui-monospace,Menlo,monospace;background:#fff;border:1px solid #C9D6E2;border-bottom-width:2px;border-radius:6px;padding:1px 6px;color:#0B2A45}
.foot{color:#7B8FA3;font-size:13.5px}
@media(max-width:900px){.lay{grid-template-columns:1fr;gap:22px;padding-top:0}th{width:34%}
.top{flex-wrap:wrap}.top .r{margin-left:0;width:100%;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}.top .r a{white-space:nowrap;font-size:13px;padding:7px 13px}
.hh{gap:14px;margin-top:22px;align-items:flex-start}.hh img{width:64px;height:64px;border-radius:16px}.lead{font-size:15px}.hero{padding-bottom:28px}
nav.toc{position:sticky;top:0;z-index:5;display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;border-radius:0;margin:0 -4vw;padding:9px 4vw;max-height:none;box-shadow:0 6px 16px rgba(11,42,69,.1)}nav.toc::-webkit-scrollbar,.top .r::-webkit-scrollbar{display:none}
nav.toc .t{display:none}nav.toc a{white-space:nowrap;flex:none;background:#F2F8FC;border-radius:999px;padding:6px 13px;font-size:13.5px;gap:6px}nav.toc a.on{background:#0F75BC;color:#fff}nav.toc a.on b{color:#FFD2C2}nav.toc a b{min-width:0}
html{scroll-padding-top:64px}h2{font-size:24px}h3{font-size:18px;margin-top:26px}p,ol.st>li{font-size:15.5px}.intro{font-size:16px}table{font-size:14px}th,td{padding:9px 10px}ol.st>li{padding-left:38px}
main section{padding-bottom:34px;margin-bottom:34px}.note,.warn{font-size:14.5px}figure{margin:14px 0 18px}.tag{white-space:normal}}
@media print{.hero{color:#000;background:none;padding:0}.lead{color:#333}.btn,.top .r,nav.toc{display:none}.lay{display:block}main section{break-inside:auto}figure,table,.note,.warn{break-inside:avoid}}'''
T = lambda s: f'<span class="tag">{s}</span>'
K = lambda s: f'<kbd>{s}</kbd>'
def P(s): return f'<p>{s}</p>'
def H(s): return f'<h3>{s}</h3>'
def ST(*a): return '<ol class="st">' + ''.join(f'<li>{x}</li>' for x in a) + '</ol>'
def TB(*rows): return '<table>' + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in rows) + '</table>'
def N(s): return f'<div class="note">{s}</div>'
def W(s): return f'<div class="warn">{s}</div>'
def IMG(shot, cap): return f'<figure><a class="sh" href="../../shots/{shot}.jpg" target="_blank" rel="noopener"><i><s></s><s></s><s></s></i><img loading="lazy" src="../../shots/{shot}.jpg" alt="{cap}"></a><figcaption>{cap}</figcaption></figure>'
def FAQ(*qa): return '<dl class="faq">' + ''.join(f'<dt>{q}</dt><dd>{a}</dd>' for q, a in qa) + '</dl>'

def page(slug, name, kicker, lead, app, other, chapters, title=None, btn=None, icon=None):
    title = title or f'{name} 메뉴얼'
    btn = btn or (f'../../{app}/', f'{name} 열기 →')
    icon = icon or f'../../{app}/icon-512.png'
    toc = ''.join(f'<a href="#c{i+1}"><b>{i+1}</b><span>{c[0]}</span></a>' for i, c in enumerate(chapters))
    secs = ''.join(f'<section id="c{i+1}"><div class="cn">CHAPTER {i+1}</div><h2>{c[0]}</h2><p class="intro">{c[1]}</p>{"".join(c[2])}</section>' for i, c in enumerate(chapters))
    html = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>{title}</title><link rel="icon" href="../../{app}/icon-192.png"><meta name="theme-color" content="#0B2A45">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>{CSS}</style></head><body>
<header class="hero"><div class="wrap">
<div class="top"><img src="../../icon-192.png" alt=""><a href="../../">MayFlower English</a><span class="r"><a href="../">설치 가이드</a>{"".join(f'<a href="../{o[0]}/">{o[1]}</a>' for o in other)}<a href="../../">← 첫 화면</a></span></div>
<div class="hh"><img src="{icon}" alt=""><div><div class="k">{kicker}</div><h1>{title}</h1><p class="lead">{lead}</p></div></div>
<a class="btn" href="{btn[0]}">{btn[1]}</a>
</div></header>
<div class="wrap lay"><nav class="toc"><div class="t">목차</div>{toc}</nav>
<main>{secs}
<p class="foot">화면 속 학생 이름과 점수는 설명을 위해 지어낸 것입니다. 그림을 누르면 크게 볼 수 있습니다. 이 페이지는 인쇄해서 책자로 써도 됩니다(Ctrl + P).</p></main></div>
<script>const L=[...document.querySelectorAll('nav.toc a')],S=L.map(a=>document.querySelector(a.getAttribute('href')));addEventListener('scroll',()=>{{let k=0;S.forEach((s,i)=>{{if(s.getBoundingClientRect().top<140)k=i}});L.forEach((a,i)=>a.classList.toggle('on',i===k));const n=L[k].parentNode;if(n.scrollWidth>n.clientWidth)n.scrollLeft=L[k].offsetLeft-n.clientWidth/2+L[k].offsetWidth/2}},{{passive:true}});</script>
</body></html>'''
    d = f'{out}/guide/{slug}'; os.makedirs(d, exist_ok=True); open(f'{d}/index.html', 'w', encoding='utf8').write(html)

# ───────────────────────── Logbook ─────────────────────────
LOG = [
('시작하기', 'Logbook은 선생님 한 명이 자기 수업을 적는 항해일지입니다. 기록은 컴퓨터가 아니라 학원 OneDrive의 「MayFlower 성적관리」 폴더에 저장되기 때문에, 처음 열 때 그 폴더와 선생님 이름을 알려 줘야 합니다.', [
 H('처음 열 때'),
 ST(f'Chrome 또는 Edge로 Logbook을 열고 {T("폴더 고르기")} 를 누릅니다.',
    'OneDrive 안의 <b>MayFlower 성적관리</b> 폴더를 고릅니다. 브라우저가 「수정 허용」을 물으면 허용합니다.',
    f'이름 화면에서 자기 이름 버튼을 누릅니다. 처음이라면 아래 칸에 이름을 적고(예: Mr. Han) {T("시작")} 을 누릅니다.',
    '오늘 수업 화면(Today)이 열리면 준비가 끝난 것입니다.'),
 IMG('logbook-gate', '첫 화면. 폴더를 한 번 골라 두면 다음부터는 허용만 누르면 됩니다.'),
 IMG('logbook-gate2', '선생님 고르기. 선생님마다 기록 파일이 따로 만들어집니다.'),
 H('한 컴퓨터를 두 선생님이 함께 쓸 때'),
 P('한 컴퓨터에서 두 명 이상이 Logbook을 열어 본 적이 있으면, 그다음부터는 열 때마다 「어느 선생님이세요?」가 먼저 나옵니다. 그 컴퓨터를 쓰는 선생님 이름만 큰 버튼으로 나오고, 지난번에 쓴 선생님에는 「지난번」 표시가 붙습니다. 혼자 쓰는 컴퓨터는 지금처럼 묻지 않고 바로 열립니다.'),
 TB(('쓰는 중에 바꾸기', '오른쪽 위 선생님 이름 옆의 「바꾸기」를 누르면 적던 내용을 저장하고 선생님 고르기로 갑니다.'),
    ('다른 선생님', '목록에 없는 선생님은 「다른 선생님」을 눌러 고르거나 이름을 적습니다.'),
    ('목록에서 빼기', '이름 버튼 오른쪽 위 ✕를 누르면 이 컴퓨터의 목록에서만 빠집니다. 기록은 그대로 남습니다. 한 명만 남으면 다시 묻지 않습니다.')),
 N('선생님 목록은 그 컴퓨터의 브라우저에만 기억됩니다. 비밀번호는 없으니 자기 이름을 눌렀는지 오른쪽 위에서 한 번 확인해 주세요.'),
 N('이름은 기록 파일 이름이 됩니다(<b>레슨플래너/수업기록_이름.json</b>). 집과 학원에서 같은 이름을 골라야 같은 기록이 보입니다. 철자가 다르면 새 파일이 생깁니다.'),
 H('화면 위쪽 메뉴'),
 TB(('Today', '오늘 수업. 출석, 숙제, Lesson plan, 시험 점수를 적는 곳'),
    ('Week', '한 주 계획표. 앞으로의 수업을 미리 계획하는 곳'),
    ('Classes', '반, 교재, 학생 명단 관리'),
    ('Print', 'Absentee Note, 출석부, Lesson plan 인쇄. 옆의 주황 숫자는 아직 뽑지 않은 Absentee Note 수'),
    ('Settings', '폴더, 이름, 되돌리기, 방학, Homework Sheet, 사진'),
    ('오른쪽 위', '마지막 저장 시각과 선생님 이름. 이름 옆 「바꾸기」로 다른 선생님 기록을 엽니다.')),
 H('저장'),
 P('저장 버튼은 없습니다. 무엇이든 바꾸면 몇 초 뒤에 자동으로 저장되고, 오른쪽 위에 「오전 10:05 저장됨」처럼 표시됩니다. 창을 닫기 전에 이 표시가 방금 시각인지만 확인하세요.'),
 W('Logbook은 <b>한 번에 한 곳에서만</b> 여세요. 다른 컴퓨터나 다른 탭에서 같은 이름으로 열면 먼저 열려 있던 창은 저장을 멈추고 「다른 곳에서 열렸어요」라고 알려 줍니다. 그 창에서 계속 쓰려면 「여기서 계속 쓰기」를 누르면 됩니다.'),
]),
('Today: 오늘 수업 고르기', 'Today는 하루 수업을 시간 순서로 보여 줍니다. 위쪽 물결 위의 점 하나가 수업 하나입니다.', [
 IMG('logbook-today', 'Today 화면. 위는 오늘의 반, 아래는 고른 반의 기록입니다.'),
 TB(('물결 위의 점', '오늘 수업할 반. 누르면 그 반의 기록이 아래에 열리고 배가 그 점으로 이동합니다. 기록을 마친 반은 색이 채워집니다.'),
    ('‹ Today ›', '하루씩 앞뒤로 이동. 가운데 Today를 누르면 오늘로 돌아옵니다. 지난 수업을 고치거나 다음 수업을 미리 준비할 때 씁니다.'),
    ('반 이름 줄', '수업 시간, 과목, 날짜와 함께 출석 인원, 숙제 완료율이 고리로 보입니다.'),
    ('기록 완료', '출석과 숙제가 모두 적힌 수업에 붙는 표시'),
    ('계획 인쇄', '이 수업의 Lesson plan 한 장 인쇄'),
    ('출석부 인쇄', '이 반의 출석부 인쇄 화면으로 이동'),
    ('반 보기', 'Classes의 이 반 화면으로 이동'),
    ('기록 지우기', '이 수업의 기록을 통째로 지움. 잘못 만든 기록에만 쓰세요.')),
 N('시간표에 있는 수업이라도 무엇인가 적기 전에는 기록으로 저장되지 않습니다. 구경만 하고 나가면 파일은 바뀌지 않습니다.'),
 N('토요일은 토요일 수업이 있는 반이 있을 때만 날짜 이동에 나타납니다. 방학(Settings의 Breaks)에 넣은 날에는 수업이 나오지 않습니다.'),
]),
('출석과 숙제 적기', '수업 화면 왼쪽의 <b>Attendance · Homework</b> 표에서 학생 한 줄이 한 명입니다.', [
 IMG('logbook-attendance', '출석(Att), 숙제(HW), 메모(Note) 칸'),
 H('순서'),
 ST(f'표 위 오른쪽의 {T("전원 출석")} 을 누릅니다. 아직 표시하지 않은 학생이 모두 출석으로 채워집니다.',
    '지각, 조퇴, 결석한 학생만 <b>Att</b> 칸을 눌러 바꿉니다. 누를 때마다 ○ 출석(초록), △ 지각(노랑), ▽ 조퇴(파랑), ✕ 결석(빨강) 순서로 바뀝니다.',
    '<b>HW</b> 칸을 눌러 숙제를 표시합니다. ○ 다 함(초록), △ 일부(노랑), ✕ 안 함(빨강) 세 가지입니다.',
    '칸을 <b>길게 누르거나 오른쪽 클릭</b>하면 선택지가 한꺼번에 나옵니다. 원하는 것을 바로 고르거나 「표시 지우기」로 비울 수 있습니다.',
    f'모두 숙제를 해 왔으면 {T("전원 숙제 완료")} 를 누르고, 안 해 온 학생만 고칩니다. 결석한 학생과 이미 표시한 학생은 건드리지 않습니다.',
    '적어 둘 것이 있으면 <b>Note</b> 칸의 「메모」를 눌러 짧게 적습니다.'),
 H('키보드로 빠르게'),
 TB((f'{K("P")} {K("L")} {K("E")} {K("A")}', '고른 학생의 출석을 Present, Late, Early dismissal(조퇴), Absent로'),
    (f'{K("1")} {K("2")} {K("3")}', '숙제를 다 함, 일부, 안 함으로'),
    (f'{K("↑")} {K("↓")}', '위아래 학생으로 이동')),
 H('결석한 학생'),
 P(f'결석으로 표시하면 이름 옆에 {T("Absentee note")} 가 붙고, Print 메뉴의 숫자가 하나 늘어납니다. 누르면 그 학생의 Absentee Note 미리보기로 갑니다. 인쇄 방법은 7장을 보세요.'),
 N('아무도 표시하지 않은 수업은 출석 기록이 없는 수업으로 남습니다. 전원 출석이어도 「전원 출석」을 한 번 눌러야 기록됩니다. 두 버튼은 이미 표시한 칸을 덮어쓰지 않으니 언제 눌러도 안전합니다.'),
 P('표 아래 줄에는 출석, 지각, 조퇴, 결석 인원과 숙제를 낸 인원이 자동으로 합산되어 나옵니다. 여기 적은 출석과 숙제는 Compass의 「수업 성실도」에 모입니다. 조퇴는 Compass에서 출석으로 셉니다.'),
 H('이름 옆의 사진과 색 점'),
 TB(('학생 사진', '사진 폴더를 연결한 컴퓨터에서는 이름 앞에 사진이 나옵니다. 사진 크기는 화면 높이와 창 폭에 맞춰 자동으로 정해지고(큰 모니터에서 더 크고, 창이 좁으면 사진·이름·표시가 함께 줄어들며 Absentee note 표시는 이름 아래 작은 「Note」로 바뀝니다), 마우스를 올리면 더 크게 보입니다.'),
    ('노란 점 · 빨간 점', 'Compass가 성적, 출석, 숙제 기록으로 매긴 학생 상태입니다. 노랑은 「지켜봐요」, 빨강은 「도와주세요」입니다. 점에 마우스를 올리면 이유가 나옵니다. 학생이 화면을 볼 수 있어서 글자 없이 색으로만 표시합니다. Logbook에서는 바꿀 수 없습니다.')),
 H('버튼 색 읽는 법'),
 TB(('하늘색 알약 버튼', '누르는 버튼입니다. 「Homework Sheet에서 불러오기」, 「직접 고치기」, 「전원 출석으로 기록」처럼 대부분의 동작이 이 모양입니다.'),
    ('주황', '주의해서 볼 것과 그 화면에서 가장 중요한 버튼 하나에만 씁니다. 숙제의 강조 문장, Print 옆 숫자가 주황입니다.'),
    ('빨강', '결석, 안 함, 그리고 「기록 지우기」처럼 되돌리기 어려운 동작')),
]),
('Quiz와 Book Test 점수', '시험을 본 날에는 출석 표에 점수 칸을 붙입니다. Quiz는 선생님이 학생 상태를 빠르게 보는 용도이고, Book Test는 Compass에서 성적으로 가져갑니다.', [
 H('Quiz'),
 ST(f'출석 표 오른쪽 위의 {T("+ Quiz")} 를 누릅니다.',
    '표 아래에 생긴 상자에 <b>이름</b>(예: Voca Quiz 12), <b>만점</b>, <b>통과</b> 점수를 적습니다. 통과 칸을 비워 두면 만점의 70%가 통과 점수입니다.',
    '학생 줄에 생긴 점수 칸에 점수를 적습니다. 적는 순간 옆에 <b>백분율</b>이 나오고, 통과 점수에 못 미친 학생에게만 「↻ 재시험」 표시와 재시험 점수 칸이 나옵니다.',
    '재시험을 봤다면 그 학생 줄에 생긴 <b>재</b> 칸에 그 점수를 적습니다. 처음 점수는 그대로 남고, 표시는 「↻ 80% 통과」처럼 재시험 결과로 바뀝니다. 재시험도 통과 점수에 못 미치면 「다시」로 나옵니다.'),
 IMG('logbook-quiz', 'Quiz 점수를 적은 모습. 점수 옆에 백분율과 통과, 재시험 여부가 나오고 아래에 반 요약이 나옵니다. (연습용 가짜 자료)'),
 P('상자 아래 한 줄에는 반 평균, 응시 인원, 통과한 학생 수, 재시험 대상 수, 통과 점수가 나옵니다. Book Test는 통과와 재시험 표시 없이 백분율과 평균, 최고, 최저만 나옵니다.'),
 H('레슨 플랜에 적으면 점수 칸이 저절로 열립니다'),
 P('Lesson plan의 단계에 「Quiz」나 「퀴즈」가 들어 있으면 Quiz 점수 칸이, 「Book Test」나 「북테스트」가 들어 있으면 Book Test 점수 칸이 저절로 열립니다. Quiz 이름은 그 단계에 적은 글을 그대로 씁니다. 워크북 레슨플랜에 들어 있는 경우도 같습니다. 점수를 하나도 적지 않으면 아무것도 저장되지 않으니, 그날 시험을 안 봤다면 그냥 두어도 됩니다.'),
 P('상자 오른쪽의 ×를 누르면 그 수업의 시험 칸이 없어지고, 레슨 플랜에 Quiz가 적혀 있어도 다시 열리지 않습니다. 다시 필요하면 「+ Quiz」나 「+ Book Test」를 누릅니다.'),
 H('Book Test'),
 ST(f'{T("+ Book Test")} 를 누르고 상자에서 <b>책</b>을 고릅니다. 이 반의 교재가 목록에 나옵니다.',
    '워크북이 있는 책은 영역별 칸(A Words, B Characters, C Reading check, D Sequence, E Writing 등)이 생깁니다. 영역 점수를 넣으면 <b>Total</b>과 백분율이 자동으로 계산됩니다.',
    f'{K("Enter")} 를 누르면 같은 영역의 아래 학생으로 내려갑니다. 세로로 쭉 입력하면 빠릅니다.',
    '영역 정보가 없는 책은 총점만 적습니다. 만점은 상자에서 고칠 수 있습니다.',
    f'이 시험으로 책을 끝냈다면 {T("이 책을 마친 교재로 옮기기")} 를 누릅니다. 시험 날짜가 책을 마친 날이 됩니다.'),
 IMG('logbook-booktest', 'Book Test 영역별 입력'),
 H('이 책, 우리 반 아이들에게 어땠나요?'),
 P('Book Test 점수를 한 명이라도 적으면 상자 아래에 질문이 한 번 나옵니다. 「쉬웠다」(도움 없이 읽고 금방 끝냄), 「맞았다」(조금 도와주면 따라옴), 「어려웠다」(여러 명이 놓침) 가운데 하나만 누르면 됩니다. 쉬웠다나 어려웠다를 고르면 이유(주제, 구조, 분량, 단어, 배경지식)를 하나 고를 수 있지만 안 골라도 됩니다. 답한 뒤에는 한 줄로 접히고 「바꾸기」로 고칠 수 있습니다. 「건너뛰기」를 누르면 그 시험에서는 다시 묻지 않습니다.'),
 N('이 답은 Compass가 모아서 그 책의 MF 레벨을 다듬는 데 씁니다. 두 반 이상이 같은 쪽으로 답하고 반대 답이 없을 때만 한 단계 움직입니다(Compass 메뉴얼의 교재 목록 장).'),
 N('여기 적은 Book Test는 자동으로 성적에 들어가지 않습니다. Compass의 「수업 기록」 화면에서 「성적에 추가」를 눌러야 들어갑니다(Compass 메뉴얼 7장).'),
]),
('Lesson plan 쓰기', '수업 화면 오른쪽 아래의 Lesson plan은 Aim, Do Now, 단계별 계획으로 되어 있습니다. 워크북 레슨플랜이 있는 책은 대부분 자동으로 채워집니다.', [
 IMG('logbook-plan', '워크북 레슨플랜을 불러온 모습'),
 H('워크북 레슨플랜이 있는 책'),
 ST('오늘이나 앞으로의 수업을 열면 그 반이 지난번에 한 다음 차시가 자동으로 들어옵니다. 위에 「Unit 2 · Lesson 3」처럼 표시됩니다.',
    '차시가 맞지 않으면 옆의 ‹ › 로 앞뒤 Lesson으로 옮깁니다.',
    '<b>Workbook</b> 쪽수와 <b>준비</b>(미리 확인하고 가져올 것)를 확인합니다.',
    f'내용을 고치고 싶으면 {T("직접 쓰기")} 를 누릅니다. 그 수업만 바뀌고 워크북 원본은 그대로입니다.',
    f'다시 원래대로 하려면 {T("워크북 레슨플랜 불러오기")} 를 누릅니다.'),
 N('레슨플랜이 있는 책은 Classes의 Books에서 「레슨플랜 있음」 표시로 알 수 있습니다. 지금은 18권입니다(Settings에서 목록 확인).'),
 H('직접 쓸 때'),
 P('메모장처럼 한 줄에 한 단계씩 씁니다.'),
 TB((K('Enter'), '새 줄'), (K('Tab'), '하위 항목으로(설명이나 질문 목록)'), (f'{K("Shift")} + {K("Tab")}', '상위 항목으로'),
    ('분', '줄 끝에 「10분」이나 「10m」을 쓰거나 오른쪽 숫자 칸을 누르면 시간이 붙습니다. 한 번 누를 때마다 5분씩 늘어납니다.'),
    ('시간 막대', '단계별 시간의 합이 수업 시간(예: 48 / 50분)에 맞는지 보여 줍니다.'),
    ('자주 쓰는 단계', 'Check homework, Reading, Discussion, Practice, Review, Wrap-up 같은 버튼을 누르면 그 줄이 추가됩니다.'),
    ('지난 수업 계획 가져오기', '이 반의 지난 계획을 그대로 복사해 온 뒤 고칩니다.')),
 H('수업 중: 자동 타이머'),
 P('오늘 수업은 반의 수업 시간에 맞춰 타이머가 저절로 켜지고 꺼집니다. 누를 것은 없습니다. 「수업 중 · 12분 지남 · 38분 남음」과 함께, 단계에 적은 시간을 기준으로 지금쯤 어느 단계인지 표시됩니다. 시간은 기록으로 남지 않습니다.'),
 H('수업 후: 한 것 체크하고 못 한 것 넘기기'),
 ST('수업이 끝나면 실제로 한 단계의 네모를 눌러 체크합니다. 다 했으면 「전부 했음」 한 번이면 됩니다.',
    '못 한 단계가 있으면 「못 한 N개 다음 수업으로 넘기기」를 누릅니다. 그 반의 다음 수업 계획 맨 앞에 들어가고, 이 수업에는 → 표시가 남습니다.',
    '결석생에게 주는 Absentee Note의 「Things to cover」에는 체크한 단계만 나옵니다. 체크를 하나도 하지 않은 수업은 지금처럼 계획 전체가 나옵니다.'),
 N('체크 칸은 오늘과 지난 수업에만 보입니다. 앞으로 할 수업에는 계획만 적습니다.'),
 P('<b>Aim</b>에는 오늘 수업의 목표 한 줄, <b>Do Now</b>에는 학생들이 들어오자마자 할 일을 적습니다. 용어는 영어로 두고 내용은 한글로 써도 됩니다.'),
 H('줄 옮기기와 다른 반 수업에 넣기'),
 P('줄 맨 앞의 점 여섯 개 손잡이를 끌면 순서를 바꿀 수 있습니다. 큰 줄을 옮기면 그 아래 하위 항목도 같이 따라갑니다. 손잡이를 한 번 누르면 「위로」, 「아래로」, 「다른 반 수업에 넣기」, 「이 줄 지우기」 메뉴가 나옵니다.'),
 P('「다른 반 수업에 넣기」는 계획 아래 버튼으로도 열 수 있습니다. 보낼 줄을 체크하고, 받을 반과 날짜를 고른 다음 「복사해서 넣기」 또는 「옮기기 (여기서는 빼기)」를 누릅니다. 같은 책을 쓰는 반이 있으면 그 반들이 먼저 나오고, 「모든 반 보기」로 다른 반도 고를 수 있습니다. 고른 줄은 받는 수업 계획의 맨 끝에 들어가며, 그 수업에 워크북 레슨플랜이 있으면 그 뒤에 붙습니다.'),
 N('여기 쓴 계획의 큰 줄은 결석생 Absentee Note의 「Things to cover」 체크리스트가 됩니다. 하위 항목은 그 아래 작은 항목으로 들어갑니다.'),
 H('Progress와 Notes'),
 P('<b>Progress</b>는 교재 진도입니다. − + 로 오늘까지 나간 Chapter나 Unit을 맞춥니다. <b>Notes</b>에는 수업 뒤 남길 말을 자유롭게 적습니다.'),
]),
('Homework 불러오기', '숙제는 학원 Homework Sheet(Word 파일)에서 불러옵니다. 학생에게 나눠 주는 원본과 내용이 항상 같아야 하기 때문에 Logbook에서 새로 만들지 않습니다.', [
 IMG('logbook-homework', '날짜별, 교재별로 정리된 숙제'),
 TB(('Homework to check', '오늘 검사할 숙제(지난 수업에 낸 것)'), ('Homework to assign', '오늘 낼 숙제')),
 H('처음 한 번'),
 ST(f'<b>Classes</b> 탭에서 반을 고르고 「Homework Sheet」 칸의 {T("파일 고르기")} 를 눌러 그 반의 숙제표 Word 파일을 고릅니다. 반마다 한 번씩 합니다.',
    '파일 안에 줄이 여러 개면 어느 줄이 내 숙제인지 골라 줍니다. 그 뒤로는 기억합니다.'),
 H('매 수업'),
 ST(f'{T("Homework Sheet에서 불러오기")} 를 누릅니다. 그 반의 숙제가 날짜, 교재, 번호 순서로 정리되어 들어옵니다.',
    '원본 파일을 고쳤다면 다시 한 번 누르면 새 내용으로 바뀝니다.',
    f'이 수업만 다르게 하고 싶으면 {T("직접 고치기")} 로 글을 바로 고칩니다. {T("지난 숙제 가져와 고치기")} 는 지난 수업의 숙제를 복사해 옵니다.'),
 H('반마다 숙제표 파일 연결하기'),
 P('Homework Sheet는 반마다 파일이 따로 있으므로 반마다 한 번씩 연결합니다. 그 반에서 처음 「Homework Sheet에서 불러오기」를 누르면 파일을 고르라고 묻고, 그 뒤로는 기억합니다. <b>Classes</b> 탭에서 반을 고르면 「Homework Sheet」 칸에 연결된 파일 이름이 보이고 「파일 바꾸기」로 다른 파일로 바꿀 수 있습니다. 연결은 그 컴퓨터의 브라우저에 저장되므로 다른 컴퓨터에서는 한 번씩 다시 골라야 합니다.'),
 H('자동으로 불러오기'),
 P('파일을 연결해 둔 반은, 오늘부터 2주 안의 수업을 열 때 숙제 칸이 비어 있으면 알아서 불러옵니다. 숙제표에 그 날짜가 아직 없거나 이미 적어 둔 글이 있으면 건드리지 않습니다. 브라우저가 파일 권한을 다시 물어야 하는 날에는 「Homework Sheet에서 불러오기」를 한 번 눌러 주세요.'),
 H('줄(Row) 고르기'),
 P('한 파일 안에 줄이 여러 개면(선생님이나 교재가 여러 개) 어느 줄이 내 숙제인지 정해야 합니다. Classes 탭의 「Homework Sheet」 칸에서 「줄 고르기 / 줄 바꾸기」를 누르고 내가 가르치는 줄만 체크합니다. 고르지 않으면 선생님 이름과 교재로 알아서 찾고, 못 찾을 때만 물어봅니다.'),
 N('쪽수와 Unit은 굵게, 괄호 안 설명은 흐리게 보이도록 화면에서만 정리합니다. 저장되는 글은 원본 그대로입니다.'),
 N('숙제표에서 쓴 글자색과 형광펜은 Logbook에서도 같은 색으로 보입니다. 3.8.0 이전에 불러온 숙제나 손으로 고친 줄에는 색이 없으니, 색이 필요하면 「Homework Sheet에서 불러오기」를 다시 눌러 주세요.'),
]),
('Print: 인쇄물 세 가지', 'Print 메뉴에는 Absentee notes, Attendance sheets, Lesson plans가 차례로 있습니다. 모두 학원 종이 양식에 맞춰 나옵니다.', [
 IMG('logbook-print', 'Print 화면'),
 H('Absentee notes (결석생 안내문)'),
 P('결석 표시에서 자동으로 만들어집니다. 따로 쓸 것이 없습니다.'),
 ST('목록에서 뽑을 학생을 확인합니다. 기본은 <b>아직 안 뽑은 것</b>만 보이고, 「최근 두 달 전체」로 바꾸면 이미 뽑은 것도 보입니다.',
    '학생을 누르면 오른쪽에 미리보기가 나옵니다.',
    f'뽑지 않을 학생은 체크를 풉니다. {T("전체 해제")} 를 누르면 한 번에 모두 풀리고, 다시 누르면 모두 체크됩니다. 미리보기를 눌러도 체크한 상태는 그대로 남습니다.',
    f'{T("선택한 안내문 인쇄")} 를 누릅니다. 버튼의 숫자가 뽑을 장수입니다. 인쇄한 것은 목록에서 빠지고 메뉴의 숫자도 줄어듭니다.'),
 P(f'인쇄할 필요가 없는 안내문(직접 설명해 준 경우 등)은 체크한 뒤 {T("인쇄 없이 처리")} 를 누릅니다. 인쇄한 것과 똑같이 목록에서 빠지고 메뉴의 숫자도 줄어듭니다. 잘못 눌렀다면 「최근 두 달 전체」에서 그 줄의 「처리됨 · 되돌리기」를 누릅니다. 인쇄했던 것을 다시 목록에 올릴 때도 같은 버튼을 씁니다.'),
 P('인쇄 크기는 예전 플래너와 같습니다. A4 한 장에 두 장씩 나란히 나오고, 한 장은 가로 약 9cm, 세로 13cm 정도입니다. 내용이 짧으면 한 쪽에 네 장까지 들어가고, 숙제가 길면 그만큼 길어집니다.'),
 IMG('logbook-note', 'Absentee Note 미리보기'),
 TB(('CLASS / NAME', '반과 학생 이름'), ('ABSENT DATE', '결석한 날'), ('TEACHER / BOOK', '선생님과 교재'),
    ('Things to check (Homework)', '그날의 숙제. 날짜와 교재별로 체크 칸이 붙습니다.'),
    ('Things to cover (in class)', '그날 Lesson plan의 단계. 시간은 빼고 체크리스트로 들어갑니다.')),
 N('안내문 내용이 비어 있다면 그날 수업의 Lesson plan이나 Homework를 적지 않은 것입니다. Today에서 그날로 가서 채우면 안내문에도 들어갑니다.'),
 H('Attendance sheets (출석부)'),
 ST('<b>월수금 반</b> 또는 <b>화목 반</b>을 고릅니다. 두 묶음은 요일이 달라 따로 인쇄됩니다.',
    '종류를 고릅니다. <b>A</b>는 출석, <b>H</b>는 숙제, <b>A + H</b>는 둘 다입니다.',
    '기간을 <b>2주</b> 또는 <b>4주</b>로 정하고 ‹ › 로 시작 주를 옮깁니다.',
    '<b>기록 채우기</b>를 켜면 이미 적은 출석과 숙제가 표에 들어간 채로 나옵니다. 끄면 빈 양식입니다.',
    f'{T("인쇄")} 를 누릅니다.'),
 H('Lesson plans (수업 계획서)'),
 P('인수인계나 대강 때 넘겨줄 계획서입니다.'),
 ST('<b>모든 반</b> 또는 반 하나를 고릅니다.',
    '날짜 범위를 정합니다. 「이번 주」, 「다음 주」, 「앞으로 2주」 버튼을 쓰면 빠릅니다.',
    f'{T("수업별로 인쇄")} 를 누릅니다. 수업 하나가 한 장으로 나옵니다.'),
 IMG('logbook-printplans', 'Lesson plans 인쇄 상자'),
 P('한 장에는 Aim, Do Now, Lesson plan, 숙제, Notes와 워크북 차시, 준비물이 들어갑니다. 계획을 쓰지 않은 수업은 빠집니다.'),
 N('인쇄 창에서 대상을 「PDF로 저장」으로 바꾸면 파일로 보낼 수 있습니다.'),
]),
('Week: 한 주 계획하기', 'Week는 한 주의 모든 수업을 표로 보여 줍니다. 미리 계획을 세우거나 빠진 기록을 찾을 때 씁니다.', [
 IMG('logbook-week', 'Week 화면. 월수금 반과 화목 반이 따로 나옵니다.'),
 TB(('‹ This week ›', '주 단위로 이동'),
    ('기록됨', '출석이나 숙제가 적힌 수업'), ('계획됨', 'Lesson plan만 있는 수업. 워크북 차시(U2 · L3)와 Aim이 함께 보입니다.'), ('계획 없음', '아직 아무것도 없는 수업'),
    ('칸 누르기', '그날 그 반의 수업 화면으로 이동')),
 H('한 주를 한 번에 계획하기'),
 ST('계획할 주로 이동합니다.',
    f'{T("워크북 차시로 빈 칸 채우기")} 를 누릅니다. 오늘 이후의 빈 칸에 각 반의 다음 차시가 순서대로 들어갑니다.',
    '칸을 눌러 들어가 고칠 곳만 고칩니다.',
    f'{T("이 주 계획 인쇄")} 를 누르면 그 주 계획서가 인쇄 화면으로 넘어갑니다.'),
 N('빈 칸 채우기는 워크북 레슨플랜이 있는 책을 쓰는 반에만 적용됩니다. 이미 계획이 있는 칸과 지난 날짜는 건드리지 않습니다.'),
]),
('Classes: 반, 교재, 학생', '왼쪽에서 반을 고르면 오른쪽에 그 반의 설정이 나옵니다. 반 목록은 Mon · Wed · Fri와 Tue · Thu로 나뉘어 있습니다.', [
 IMG('logbook-classes', 'Classes 화면'),
 H('반 추가'),
 ST(f'왼쪽 위 {T("+ 반 추가")} 를 누릅니다.',
    '「어느 반을 가르치세요?」 화면에서 가르치는 반을 모두 누른 뒤 「고른 N개 반 추가하기」를 누릅니다. 명단이 함께 들어옵니다. 처음 들어왔을 때는 Today 화면의 「내 반 고르기」 버튼으로도 여기에 옵니다.',
    '명단에 없는 반(특강 등)은 아래의 「빈 반으로 만들기」를 누릅니다.'),
 IMG('logbook-addclass', '반 추가. 학원 명단의 반에서 고릅니다.'),
 N('추가한 반은 왼쪽 목록에 「설정 필요」 표시가 붙습니다. 반을 눌러 요일, 시간, 과목, 교재를 정하면 위쪽 「처음 설정」 줄에 ✓가 하나씩 켜지고, 다 채우면 표시가 사라집니다. 요일을 정해야 Today에 수업이 나타납니다.'),
 H('Class setup'),
 TB(('Days', 'Mon·Wed·Fri 또는 Tue·Thu 묶음을 누르거나 요일을 하나씩 고릅니다. Sat도 있습니다.'),
    ('Time', '시작 시각과 수업 길이(40, 50, 60, 80분)'),
    ('Subject', 'Fiction, Non-fiction, Grammar. 한 반에서 여러 과목을 맡으면 여러 개를 고릅니다.'),
    ('Color', 'Today와 Week에서 이 반을 나타내는 색')),
 P('고르는 즉시 저장됩니다.'),
 H('Books'),
 ST(f'{T("＋ 교재 추가")} 를 누르고 제목을 적습니다. 책목록에 있는 제목이 제안으로 나오면 그것을 고르세요. 그래야 Compass의 교재, 로드맵과 연결됩니다.',
    '단위(Chapter, Unit, Lesson, Day, Page)와 전체 수를 정합니다.',
    '수업을 할 때마다 − + 로 진도를 맞춥니다(Today의 Progress와 같은 값입니다).',
    f'책을 끝내면 {T("교재 마침")} 을 누릅니다. 책이 수업 화면에서 빠지고 Compass에 「마친 교재」 후보로 올라갑니다.'),
 P('실수로 마쳤다면 「마친 교재 보기」에서 다시 열 수 있습니다. Book Test를 보는 책은 Book Test 상자의 「이 책을 마친 교재로 옮기기」를 쓰면 됩니다.'),
 H('Students'),
 P('학생마다 최근 8번 수업의 출석과 숙제가 점으로 보입니다. 이름 옆의 번호는 학생번호입니다.'),
 TB(('마스터 명단 다시 읽기', '학원 명단에서 반 이동, 신입생, 퇴원이 있었을 때 누릅니다. 명단이 최신으로 바뀝니다.'),
    ('×', '이 반 명단에서 학생을 뺍니다. 지난 기록은 지워지지 않습니다.')),
 N('학생을 손으로 추가하는 기능은 없습니다. 신입생은 Compass의 학생 관리에서 등록한 뒤 「마스터 명단 다시 읽기」를 누르세요.'),
 H('이 반 보관하기'),
 P('더 가르치지 않는 반은 화면 아래 「이 반 보관하기」를 누릅니다. 목록에서 사라지지만 기록은 남습니다.'),
]),
('Settings', '처음 한 번 맞춰 두면 거의 다시 볼 일이 없는 화면입니다.', [
 IMG('logbook-settings', 'Settings 화면'),
 TB(('폴더', '지금 연결된 폴더. 「바꾸기」로 다시 고릅니다.'),
    ('선생님 이름', '기록 파일 이름. 「바꾸기」로 다른 선생님 파일을 엽니다.'),
    ('저장', '마지막 자동 저장 시각'),
    ('이전 날짜로 되돌리기', '날짜를 고르고 「되돌리기」를 누르면 그날 처음 열었을 때의 모습으로 돌아갑니다. 크게 잘못 고쳤을 때 씁니다.'),
    ('Breaks', '방학과 휴원일. 시작일, 끝나는 날, 이름을 적고 「추가」. 그 기간에는 수업이 나오지 않습니다.'),
    ('Homework Sheet', '반마다 따로 연결합니다. Classes 탭의 반 화면에서 파일과 줄을 정합니다.'),
    ('학생 사진', 'Compass와 같은 사진 폴더를 고르면 학생 이름 옆에 사진이 나옵니다. 사진에 마우스를 올리면 크게 보입니다. 안 골라도 이름 첫 글자로 표시됩니다.'),
    ('워크북 레슨플랜', '불러올 수 있는 책 목록(레슨플래너/레슨팩 폴더)'),
    ('명단과 책목록', '학원 명단 파일에서 읽은 학생, 반, 책 수. Logbook은 이 파일을 읽기만 합니다.')),
 W('「이전 날짜로 되돌리기」는 그날 이후에 적은 내용을 덮어씁니다. 누르기 전에 정말 필요한지 한 번 더 생각하고, 확실하지 않으면 원장님께 먼저 알려 주세요.'),
]),
('문제가 생겼을 때', '자주 만나는 상황과 해결 방법입니다.', [
 FAQ(('지금 쓰는 것이 최신 버전인지 알고 싶습니다.', '화면 오른쪽 위, 저장 시각 옆에 「버전 3.19.0」처럼 적혀 있습니다. 새로고침하면 항상 최신 버전을 받습니다.'),
     ('열 때마다 폴더 허용을 물어봅니다.', '허용 창에서 「방문할 때마다 허용」을 고르면 다음부터 묻지 않습니다.'),
     ('「다른 곳에서 열렸어요」가 나옵니다.', '다른 컴퓨터나 탭에서 같은 이름으로 열려 있다는 뜻입니다. 쓰지 않는 쪽을 닫고, 지금 창에서 「여기서 계속 쓰기」를 누르세요.'),
     ('집에서 적은 내용이 학원에서 안 보입니다.', 'OneDrive 동기화가 끝나지 않은 것입니다. 집 컴퓨터에서 OneDrive가 「최신 상태」인지 확인한 뒤 학원에서 Logbook을 새로 고치세요. 이름을 똑같이 골랐는지도 확인하세요.'),
     ('열었는데 기록이 비어 있고 복구 화면이 나옵니다.', '기록 파일이 비었거나 이름이 바뀐 경우입니다. 화면이 제안하는 이름이 바뀐 사본이나 날짜별 백업을 고르면 됩니다. 확실하지 않으면 비어 있는 채로 시작하지 말고 원장님께 알려 주세요.'),
     ('오늘 수업할 반이 Today에 안 나옵니다.', 'Classes에서 그 반의 Days와 Time이 맞는지, Settings의 Breaks에 오늘이 들어 있지 않은지 보세요.'),
     ('학생이 명단에 없습니다.', 'Classes에서 그 반을 열고 「마스터 명단 다시 읽기」를 누르세요. 그래도 없으면 Compass 학생 관리에 등록되어 있는지 확인하세요.'),
     ('Lesson plan이 자동으로 안 채워집니다.', '그 책에 「레슨플랜 있음」 표시가 있는지 Classes의 Books에서 확인하세요. 책 제목을 책목록 제안에서 고르지 않으면 연결되지 않습니다.'),
     ('수업 기록을 잘못 만들었습니다.', '그 수업을 열고 「기록 지우기」를 누르세요. 여러 날을 잘못 고쳤다면 Settings의 「이전 날짜로 되돌리기」를 쓰세요.')),
]),
]

# ───────────────────────── Compass ─────────────────────────
COM = [
('시작하기', 'Compass는 학원 명단 파일(MayFlower_성적관리_마스터.xlsx)을 읽고 쓰는 성적 대시보드입니다. 점수 입력, 학생 관리, 분석, 리포트를 모두 여기서 합니다.', [
 ST(f'Chrome 또는 Edge로 Compass를 열고 {T("폴더 고르기")} 를 누릅니다.',
    'OneDrive의 <b>MayFlower 성적관리</b> 폴더를 고르고 수정을 허용합니다.',
    '몇 초 뒤 홈 화면이 열립니다. 왼쪽 아래에 폴더 이름, 마스터 파일, 불러온 시각이 보이면 연결된 것입니다.'),
 IMG('compass-gate', '첫 화면'),
 H('왼쪽 메뉴'),
 TB(('홈', '오늘 볼 것 요약'),
    ('입력하기', '점수 입력, 학생 관리'),
    ('살펴보기', '성적 분석, 수업 기록, 원장님 보고서, 학부모 리포트'),
    ('준비하기', '반 편성, 교재 목록, 기본 설정'),
    ('위쪽 검색', f'학생, 반, 화면 이름으로 찾기. {K("Ctrl")} + {K("K")}'),
    ('새로고침', '엑셀 파일을 다시 읽습니다. 다른 사람이 방금 입력한 내용을 볼 때 누릅니다.'),
    ('폴더 바꾸기', '왼쪽 아래. 다른 폴더를 연결합니다.')),
 W('엑셀 파일은 Compass만 씁니다. Compass를 쓰는 동안 같은 파일을 Excel에서 열어 고치지 마세요. 저장이 겹치면 한쪽 내용이 사라질 수 있습니다. 「문장은행」 탭처럼 엑셀에서 직접 고치라고 안내된 곳만 Compass를 닫고 고칩니다.'),
 N('Compass에서 저장할 때마다 무엇을 바꿨는지가 엑셀 「변경기록」 탭에 남습니다.'),
]),
('홈', '학원 전체 상태를 한 문장과 네 가지 띠로 보여 줍니다.', [
 IMG('compass-home', '홈 화면'),
 TB(('요약 문장', '재원생 중 몇 명이 잘 가고 있고 몇 명을 챙겨야 하는지'),
    ('더 끌어올려요', '목표를 이미 넘어 더 높은 과제를 줄 학생'), ('잘 가고 있어요', '목표를 향해 정상 속도로 가는 학생'),
    ('지켜봐요', '속도가 느려졌거나 한 영역이 약한 학생'), ('지금 도와요', '지금 보충이 필요한 학생'),
    ('오늘 챙길 학생', '이유와 함께 나옵니다. 이름을 누르면 학생 창이 열립니다.'),
    ('자주 하는 일', '점수 입력, 상담, 리포트로 바로 가는 버튼')),
 N('이 네 가지 상태는 시험 성적으로 계산합니다. Logbook의 Quiz 점수는 여기에 들어가지 않습니다. 기준 숫자는 「기본 설정」에서 바꿉니다.'),
]),
('점수 입력', '시험 종류에 따라 탭이 네 개 있습니다. 어느 탭이든 표에 적고 저장을 누르면 엑셀에 들어갑니다.', [
 H('Achievement Test'),
 IMG('compass-scores', 'Achievement Test 입력 표'),
 ST('<b>연도</b>와 <b>반</b>을 고릅니다. 그 반 학생이 표로 나옵니다.',
    '영역별 칸(예: 듣기 /15, 읽기 /20)에 점수를 적습니다.',
    '필요하면 <b>담임 한 줄</b>에 한마디를 적습니다(선택).',
    f'{T("확인하고 저장")} 을 누르고, 바뀐 내용을 확인한 뒤 저장합니다.'),
 TB(('파란 칸', '이번에 바꾼 칸'), ('빨간 칸', '다시 볼 칸. 만점보다 큰 숫자처럼 이상한 값입니다.'),
    ('되돌리기', '저장하기 전의 입력을 버리고 파일에 있는 값으로 돌아갑니다.'),
    ('칸 비우기', '점수를 지우고 저장하면 파일에서도 지워집니다.')),
 H('원서 Book Test'),
 IMG('compass-scores-bt', '원서 Book Test 목록'),
 P('반과 책마다 한 줄씩, Lexile, 날짜, 응시 인원, 평균, 가장 낮은 학생이 나옵니다. 「보기 ▾」를 누르면 학생별 점수가 펼쳐집니다. 위의 레벨 필터로 줄을 줄일 수 있습니다.'),
 TB(('+ 점수 직접 넣기', '반, 책, 날짜를 고르고 학생별 점수를 적습니다.'),
    ('스캔 정리 파일 가져오기', '스캔한 시험지를 정리한 파일을 한 번에 넣습니다.'),
    ('중복 줄 정리', '같은 점수가 두 번 들어갔을 때 나타납니다. 누르면 하나만 남깁니다.')),
 N('Logbook에서 선생님이 입력한 Book Test는 여기가 아니라 「수업 기록」 화면에서 가져옵니다(7장).'),
 H('Expanded Reading'),
 IMG('compass-scores-er', 'Expanded Reading'),
 P('점수가 아니라 추천 도서 목록을 <b>끝냈는지</b>만 체크합니다. 목록은 Lexile 대역별로 나뉘어 있습니다.'),
 ST('<b>반</b>을 고르고 「목록 찾기」에서 목록을 고릅니다.', '끝낸 학생을 체크하고 <b>끝낸 날짜</b>를 적습니다.', '저장합니다.'),
 H('새 시리즈 추가하기 · 시리즈 정보 고치기'),
 ST(f'목록 찾기 칸 아래의 {T("+ 새 시리즈 추가")} 를 누릅니다.',
    '시리즈 이름을 적습니다. 학원 자료(추천도서)에 같은 시리즈가 있으면 Lexile 범위를 찾아 보여 주고, 「이 값 넣기」를 누르면 채워집니다.',
    '권수와 가장 쉬운 책, 가장 어려운 책의 Lexile을 적습니다. 대표 Lexile은 비우면 가운데 값이 들어갑니다. BR 책은 0으로 적습니다.',
    '「추가하기」를 누르면 엑셀의 「ER목록」 탭에 한 줄이 생깁니다.'),
 P(f'권수가 늘었거나 Lexile을 나중에 알게 되면 시리즈를 고른 뒤 {T("시리즈 정보 고치기")} 로 바꿉니다. 이름은 학생 기록과 이어져 있어 바꿀 수 없습니다.'),
 N('Lexile을 모르면 비워 두고 추가해도 됩니다. 완료 체크와 끝낸 목록 수는 그대로 쌓이고, 읽기 수준 계산과 다음 시리즈 추천에서만 빠집니다. 비어 있는 시리즈는 목록에 「권수·Lexile 적어 주세요」라고 주황색으로 표시됩니다. 핀버튼 파일에서 새로 들어온 시리즈도 같은 방법으로 채웁니다.'),
 P('「학생관리 파일에서 가져오기」는 예전 파일의 기록을 옮길 때 씁니다. 날짜를 모르는 기록은 핀으로 표시되고, 「이번 학기 표시하기」로 이번 학기 것으로 정할 수 있습니다.'),
 H('Book List'),
 IMG('compass-scores-bl', 'Book List'),
 P('독서 기록장 권수입니다. <b>1권 = 책 200권, 0.5권 = 100권</b>이고 학기마다 0부터 다시 셉니다. 학생 줄의 −, +0.5, +1 로 맞추고 저장합니다.'),
]),
('학생 관리', '명단을 고치는 곳입니다. 신입생, 반 이동, 퇴원은 모두 여기서 합니다.', [
 IMG('compass-students', '학생 관리'),
 H('찾기'),
 P('위의 검색 칸에 이름이나 번호를 적거나 반을 고릅니다. 「재원」, 「학년이 다른 반」, 「졸업·퇴원」, 「전체」로 범위를 바꿉니다.'),
 H('한 줄의 버튼'),
 TB(('고치기', '이름, 학년, 생일, 메모 등 정보를 고칩니다.'),
    ('반 이동', '학생 한 명의 반을 바꿉니다. 이력에 남습니다.'),
    ('퇴원', '재원 명단에서 빠집니다. 성적과 기록은 남습니다.'),
    ('이력', '그동안 거친 반을 봅니다.'),
    ('분석 →', '학생 창을 엽니다.')),
 H('신입생 등록'),
 ST(f'오른쪽 위 {T("+ 신입생 등록")} 을 누릅니다.',
    '이름, 영어 이름, 성별, 생일, 학년, 반, 시작일을 적습니다. 학생번호는 자동으로 붙습니다.',
    '저장합니다. 담당 선생님은 Logbook의 Classes에서 「마스터 명단 다시 읽기」를 눌러야 명단에 나옵니다.'),
 IMG('compass-newstudent', '신입생 등록'),
 H('그 밖의 버튼'),
 TB(('명단 파일로 빈칸 채우기', '다른 명단 파일에서 생일, 시작일 같은 빈 정보를 채웁니다.'),
    ('학생 사진 짝 맞추기', '사진 폴더를 고르고 사진과 학생의 짝을 맞춥니다. 맞지 않는 것은 직접 고르거나 제외합니다. 짝을 맞춘 사진은 홈, 학생 목록, 학생 카드, 상담 화면의 이름 옆에 나옵니다. 작은 사진에 마우스를 올리면 바로 아래에 크게 보입니다. 성적 분석에서 학생 한 명을 열면 맨 위에 증명사진처럼 세로로 큰 사진이 나옵니다(인쇄에는 나오지 않습니다). 점수 입력처럼 한 반 학생이 줄로 나오는 표에서는 사진과 이름이 화면 높이에 맞춰 함께 커지고, 이름 칸은 왼쪽으로 가지런히 맞춰집니다.')),
 N('학기가 바뀌어 여러 학생을 한꺼번에 옮길 때는 「반 이동」을 하나씩 누르지 말고 「반 편성」을 쓰세요(10장).'),
]),
('학생 창', '어느 화면에서든 학생 이름을 누르면 오른쪽에 열리는 창입니다. 상담 전에 이 창 하나만 보면 됩니다.', [
 IMG('compass-student', '학생 창 위쪽'),
 TB(('맨 위', '학생번호, 학년, 반, 종합 정답률, 반 순위, 읽기 수준(추정)'),
    ('단계 문장', '지금 상태를 한 문장으로(잘 가고 있어요, 지켜봐요 등)'),
    ('영역별 막대', '듣기, 읽기 등 영역 점수와 반 평균 비교'),
    ('졸업까지 곡선', '지금 속도로 가면 졸업 목표에 언제 닿는지'),
    ('버튼', '상담 화면, 분석 자세히, 학생 정보, 리포트 미리보기, 반 분석')),
 H('수업 성실도'),
 IMG('compass-diligence', '수업 성실도 카드'),
 P('모든 선생님의 Logbook 기록에서 이 학생의 출석과 숙제를 모은 것입니다. 과목별(Fiction, Non-fiction, Grammar)로 나뉘고 선생님이 남긴 메모도 함께 보입니다. 숙제율은 다 함을 1, 일부를 0.5로 셉니다.'),
 H('시험 기록'),
 IMG('compass-tests', '시험 기록 카드'),
 P('Book Test의 영역별 점수를 같은 반 평균과 비교해 가장 강한 영역과 약한 영역을 알려 줍니다. 아래에는 Book Test 목록과 최근 3개월 Quiz 평균, 통과 점수 미달 횟수, 재시험 횟수가 나옵니다.'),
 H('담임 코멘트'),
 ST('글 상자에 직접 쓰거나 「Claude로 초안 만들기」를 누릅니다.', '초안을 읽고 고칩니다.', '「저장」을 누릅니다.'),
 N('「Claude로 초안 만들기」는 그 컴퓨터에 Claude API 키를 넣어 둔 경우에만 됩니다. Claude에는 학생번호와 점수 요약만 가고 이름은 보내지 않습니다. 이름 자리는 Compass가 나중에 채웁니다.'),
]),
('성적 분석', '레벨에서 반으로, 반에서 학생으로 내려가며 봅니다.', [
 IMG('compass-analysis', '성적 분석'),
 ST('<b>연도</b>를 고릅니다.', '레벨 카드를 누르면 그 레벨의 반이 나오고, 반을 누르면 학생이 나옵니다.', '학생을 누르면 학생 창이 열립니다.'),
 TB(('MayFlower 육각형', '듣기, 읽기, 쓰기, 이해, 책 읽기, MF 레벨 여섯 축으로 레벨의 균형을 봅니다.'),
    ('레벨 카드', '완성, 안정, 보강 필요, 미달 인원과 작년 대비, 읽기 수준 가운데 값, 보충이 필요한 인원'),
    ('다닌 기간과 성적', '오래 다닌 학생일수록 성적이 오르는지 보는 표'),
    ('반 평균과 반 안의 차이', '점 하나가 반 하나. 평균이 같아도 학생 사이 차이가 큰 반을 찾습니다.'),
    ('분석 표를 엑셀에 쓰기', '지금 보는 분석을 엑셀에 저장합니다.')),
]),
('수업 기록 (Logbook 연결)', '선생님들이 Logbook에 적은 내용이 모이는 화면입니다. 여기서 누르기 전에는 성적 파일에 아무것도 들어가지 않습니다.', [
 IMG('compass-lesson', '수업 기록 화면'),
 H('플래너에서 입력한 Book Test'),
 ST('선생님이 Logbook에서 Book Test를 입력하면 여기에 반, 책, 날짜, 인원이 나옵니다.',
    f'맞으면 {T("성적에 추가 (n명)")} 을 누릅니다. 엑셀 BookTest 탭에 들어가고 영역별 점수는 메모에 적힙니다.',
    '성적에 넣지 않을 시험은 「넘기기」를 누릅니다.'),
 IMG('compass-booktest', 'Book Test 가져오기'),
 N('같은 학생의 같은 책 점수가 스캔 등 다른 경로로 이미 들어가 있으면 그 학생은 건너뜁니다.'),
 H('선생님이 마친 교재'),
 P('Logbook에서 「교재 마침」을 누르거나 Book Test로 끝낸 책이 나옵니다. 「기록에 추가」를 누르면 반교재기록에 시작일과 마친 날이 들어가 로드맵에 반영됩니다. 아니면 「넘기기」.'),
 H('최근 4주 Quiz'),
 P('반별 Quiz 평균, 통과 점수에 못 미친 횟수, 재시험 횟수입니다. Logbook에서 통과 점수를 따로 적지 않은 Quiz는 만점의 70%를 통과 점수로 봅니다. 보기만 하는 표이고 성적에는 들어가지 않습니다.'),
 H('선생님별 기록 파일'),
 P('선생님마다 수업 수와 마지막 저장 시각이 나옵니다. 저장 시각이 오래됐다면 그 선생님 컴퓨터의 OneDrive 동기화를 확인하세요. 「학생번호 없는 기록」이 있으면 그 선생님이 Logbook에서 「마스터 명단 다시 읽기」를 눌러야 합니다.'),
 H('최근 4주 수업 성실도'),
 P('반을 고르면 학생별 출석률과 숙제율이 과목별로 나옵니다. 출석은 하루 기준(그날 수업 중 하나라도 왔는지)과 수업 기준 두 가지로 셉니다.'),
]),
('원장님 보고서', '학원 전체를 한 장으로 정리한 보고서입니다.', [
 IMG('compass-director', '원장님 보고서'),
 ST('<b>연도</b>를 고릅니다.', '「화면으로 보기」에서 내용을 확인합니다. 요약 문장, 지표 카드, 레벨별 한눈에, 먼저 보실 것 순서입니다.',
    '「인쇄용 미리보기」로 종이 모양을 확인합니다.', f'{T("인쇄 · PDF 저장")} 으로 뽑거나, 「보관함에 저장」으로 그 시점의 보고서를 남겨 둡니다.'),
]),
('학부모 리포트', '학생별 성적 리포트를 미리 보고 인쇄합니다.', [
 IMG('compass-reports', '학부모 리포트'),
 TB(('학생 리포트', '학생 한 명의 성적 리포트'), ('분기·원서 리포트', '분기와 원서 읽기 중심 리포트'), ('보관함', '이전에 저장한 리포트')),
 ST('탭을 고르고 <b>연도</b>와 <b>반</b>으로 좁힙니다.',
    '상태로 거릅니다. 「아직 출력 안 함」, 「다시 출력 필요」, 「출력 완료」.',
    '학생을 누르면 오른쪽에 미리보기가 나옵니다.',
    '「보이는 학생 모두 선택」 또는 「다시 출력 필요만」으로 고른 뒤 인쇄합니다.'),
 N('리포트 문장은 엑셀 「문장은행」 탭에서 가져옵니다. 문장을 바꾸려면 Compass를 닫고 그 탭을 직접 고치세요.'),
]),
('반 편성', '학기가 바뀔 때 학생들을 새 반으로 한꺼번에 옮기는 4단계 화면입니다.', [
 IMG('compass-placement', '반 편성'),
 ST('<b>준비</b>: 새 학기, 반 편성 날짜, 점수 기준을 정합니다.',
    '<b>반 옮기기 계획</b>: 반 단위로 어느 반이 어느 반으로 올라가는지 정합니다.',
    '<b>학생별 조정</b>: 학생마다 진급, 유급, 졸업, 퇴원 중에서 고칩니다.',
    '<b>확인·적용</b>: 바뀌는 내용을 확인하고 적용합니다.'),
 H('정원과 자리 확인'),
 P('한 반의 정원은 6명입니다. 반 이름 옆에 「4/6」처럼 들어간 학생 수와 정원이 함께 나오고, 정원을 넘으면 주황색으로 바뀝니다. 「점수로 나누기」는 반 전체로 올라온 학생이 이미 차지한 자리를 빼고, 덜 찬 반부터 정원까지만 채웁니다.'),
 TB(('자리 확인', '반이 모자란 레벨(예: 학생 27명인데 자리는 18개)과 정원을 넘긴 반을 2, 3, 4단계 위쪽에 알려 줍니다. 「반 목록」에서 「+ 새 반 이름」으로 반을 더하면 자동으로 다시 나눕니다.'),
    ('아직 반이 없는 학생', '점수가 없거나 자리가 모자라 들어가지 못한 학생입니다. 3단계에서 직접 넣습니다.'),
    ('정원을 넘겨도', '적용을 막지는 않습니다. 일부러 넘기는 경우가 있을 수 있어 알리기만 합니다.')),
 N('정원을 바꾸려면 마스터 엑셀의 설정 항목에 「반 정원」을 넣으면 그 숫자를 씁니다. 없으면 6명입니다.'),
 H('하던 계획은 자동으로 저장됩니다'),
 P('계획을 바꿀 때마다 폴더에 자동으로 저장됩니다. 창을 닫거나 다른 컴퓨터에서 열어도 「저장해 둔 계획을 이어서 열었어요」와 함께 하던 곳에서 이어집니다. 그 사이 명단이 바뀐 학생은 새 명단대로 다시 나눕니다. 「처음부터 다시」를 누르면 저장해 둔 계획도 함께 지워집니다. 두 사람이 동시에 고치면 나중에 저장한 쪽이 남으니 한 사람이 맡아 주세요.'),
 H('담당 선생님'),
 P('2단계 오른쪽 「담당 선생님」에서 새 학기 반마다 누가 맡는지 고릅니다. 목록에는 Logbook을 쓰는 선생님이 나오고, 목록에 없는 이름은 직접 적을 수 있습니다. 한 반에 여러 명을 골라도 됩니다. 같은 반이 그대로 올라가면 지금 그 반을 맡은 선생님이 먼저 들어가 있습니다. 적용하면 반 구성과 담당이 폴더에 함께 적혀서, 앞으로 Logbook이 새 학기 반을 알아서 차리는 데 쓰입니다.'),
 W('「적용」을 누르기 전까지 엑셀은 바뀌지 않습니다. 중간에 나가도 괜찮고 「처음부터 다시」로 계획을 버릴 수 있습니다. 적용은 명단 전체를 바꾸는 일이니 4단계의 요약을 꼭 읽고 누르세요.'),
 N('적용한 뒤 각 선생님은 Logbook의 Classes에서 「마스터 명단 다시 읽기」를 눌러 새 명단을 받습니다.'),
]),
('교재 목록', '학원에서 쓰는 모든 교재와 워크북 상태를 관리합니다. Book Test의 책 목록과 같은 목록입니다.', [
 IMG('compass-books', '교재 목록'),
 TB(('교재 목록', '트랙(Fiction, Non-fiction, Grammar, Voca, Phonics), Lexile, MF 레벨, 쓰는 레벨, 최근 쓴 반, Book Test, 워크북 상태, 메모'),
    ('내년 로드맵 미리보기', '내년에 쓸 교재 흐름'),
    ('워크북 추천', '워크북을 만들면 좋은 책')),
 H('책 자세히 보기'),
 IMG('compass-bookview', '책 자세히 보기 (연습용 가짜 자료)'),
 P('교재 목록에서 책 줄을 누르면 그 책을 한 장으로 자세히 봅니다. 고치는 화면이 아니라 보는 화면이라 잘못 바꿀 걱정이 없습니다. 고치려면 줄 끝이나 이 화면 위의 「고치기」를 누릅니다.'),
 TB(('맨 위 여섯 칸', 'Lexile, MF 레벨, 쓰는 레벨, 워크북 상태, 수업 주 수, Book Test 평균과 응시 인원'),
    ('지금 수업 중인 반', 'Logbook에서 이 책을 진행 중인 반과 진도, 담당 선생님'),
    ('이 책을 쓴 반', '학기와 반마다 쓴 기간, 마지막 진도, 그 반의 Book Test 평균, 선생님이 답한 「쉬웠다 / 맞았다 / 어려웠다」'),
    ('이 책은', '책소개 파일에 있는 한 줄 소개와 태그, 「왜 이 레벨인가」, Big Question, 수업 전에 알아 둘 점, Unit 목록. Fiction 원서 가운데 소개가 만들어진 책에만 나옵니다.')),
 H('로드맵 전체 지도: Star부터 졸업까지 한 장'),
 IMG('compass-roadmap-map', '로드맵 전체 지도 (연습용 가짜 자료)'),
 P('지도는 눌러 볼 수 있습니다. 반 알약에 마우스를 올리면 그 반 학생 한 명 한 명의 읽기 수준이 점으로 나오고, 내년 끝 예상까지 점선 화살표가 그려집니다. 맨 위 레벨 이름(예: Mars)을 누르면 그 레벨만 또렷해지고, 아래에 그 레벨의 반(인원, 읽기 수준, 내년 끝 예상)과 올해 읽은 Fiction 책이 쉬운 책부터 펼쳐집니다. 반을 누르면 그 반의 로드맵이, 책을 누르면 책 자세히 보기가 열립니다. 오른쪽 아래 「학생 한 명씩 보기」를 켜면 모든 학생이 점으로 깔려서 레벨마다 아이들이 얼마나 퍼져 있는지 보입니다.'),
 P('「내년 로드맵 미리보기」를 열면 먼저 「전체 지도」가 나옵니다. 가로는 레벨(Star부터 Uranus, 졸업), 세로는 읽기 수준(Lexile)입니다. 지금 아이들이 어디쯤 있고 책이 어디에 놓여 있는지를 한 장으로 봅니다.'),
 TB(('옅은 띠와 동그라미', '올해 그 레벨 반들이 실제로 읽은 Fiction 책입니다. 동그라미에 마우스를 올리면 책 이름과 Lexile이 나옵니다.'),
    ('진한 알약', '지금 그 레벨의 반입니다(MM = Mars M, SO1 = Saturn O1). 그 반 학생들 읽기 수준의 가운데 높이에 놓입니다. 누르면 그 반의 내년 로드맵이 열립니다. 테두리만 있는 알약은 읽기 수준 기록이 아직 없는 반입니다.'),
    ('파란 선', '레벨마다 반들의 가운데를 이은 길입니다. 선이 눕는 구간은 그 레벨에서 수준이 덜 오르고 있다는 뜻입니다.'),
    ('점선과 주황 선', '점선은 맨 위 레벨 반들이 지금 속도로 갔을 때의 졸업 때 예상, 주황 선은 기본 설정의 졸업 목표입니다.')),
 N('같은 아이들을 몇 해 따라간 그림이 아니라, 지금 각 레벨에 있는 아이들을 한 장에 놓은 그림입니다. 띠가 위아래로 너무 길면 그 레벨의 책 수준이 넓게 퍼져 있다는 뜻이니 교재 목록의 MF 레벨과 함께 보세요.'),
 P('위의 「전체 지도 / 한 반씩」으로 보기를 바꿉니다. 「한 반씩」에서는 레벨을 먼저 누르고 그 레벨의 반을 고릅니다. 반 이름 옆에 「자동 추천」 또는 「초안 저장」이 보여서 어느 반이 아직 안 정해졌는지 알 수 있습니다.'),
 H('한 반 로드맵: 점검 네 칸과 졸업까지 예상 로드맵'),
 IMG('compass-roadmap-class', '한 반 로드맵의 점검 네 칸과 졸업까지 예상 로드맵 (연습용 가짜 자료)'),
 P('반을 열면 맨 위에 네 칸이 나란히 나옵니다. 이 계획이 괜찮은지를 긴 글 대신 한 줄씩으로 답합니다.'),
 TB(('권고', '이 반을 「천천히 / 예상 성장 / 조금 도전」 가운데 어느 기준으로 짜는 것이 맞는지 알려 줍니다. 학생마다 Book Test 평균을 내어 우리 학원 전체 학생의 가운데 절반과 견주고, Logbook에서 선생님이 답한 「쉬웠다 / 어려웠다」도 함께 봅니다. Book Test가 두 번 넘게 있는 학생이 세 명 이상일 때만 권고를 냅니다. 등수만으로 낮추라고 하지는 않습니다.'),
    ('읽기 수준', '지금 읽기 수준에서 한 해 끝 목표까지 올리는 폭이 이 반의 예상 성장과 견주어 무리인지 봅니다.'),
    ('책 레벨', '고른 Fiction 책 가운데 몇 권이 내년 레벨에 맞는지 셉니다. 책 레벨 자료가 없으면 「평가 자료 없음」으로 나옵니다.'),
    ('졸업 목표', '이 반 학생 가운데 몇 명이 졸업 목표에 닿을 것으로 예상되는지, Uranus로 가는 반은 졸업 기준 책이 모자라지 않는지 봅니다.')),
 P('권고가 지금 보고 있는 기준과 다르면 그 칸에 「○○ 기준으로 보기」 버튼이 생깁니다. 목표 옆의 「천천히 / 예상 성장 / 조금 도전」에서 직접 골라도 되고, 권고받은 쪽에는 「권고」 표시가 붙습니다. 「천천히」는 우리 학생들의 실제 성장 가운데 느린 쪽(아래 4분의 1)만큼만 올리는 기준입니다.'),
 P('네 칸 아래 「근거와 자세한 설명 보기」를 누르면 예전처럼 목표를 정한 근거 글이 펼쳐집니다.'),
 P('「졸업까지 예상 로드맵」은 지금 레벨부터 졸업까지 해마다 한 칸씩, 가장 낮은 반도 Uranus까지 이어서 보여 줍니다. 첫 칸은 지금 짜고 있는 내년 계획 그대로이고, 뒤 칸은 「예상」입니다. 칸마다 그해의 레벨, 읽기 수준이 어디서 어디까지 갈지, 그 구간에 맞는 Fiction 책 몇 권이 나옵니다. 읽기 수준은 학생마다 같은 예측을 한 해씩 이어 본 값의 가운데이고, 책은 그 구간 안에서 그 레벨이 쓰는 책 가운데 이 반이 아직 안 읽은 책입니다. 마지막 칸은 졸업 목표에 닿는지 알려 주며, 위의 「졸업 목표」 칸과 같은 계산을 씁니다. 기록이 모자라 학생별 예측을 못 내는 반은 「예상 · 학원 평균」이라고 적고, 지금 윗 레벨 아이들이 있는 수준을 길로 삼습니다.'),
 P('오른쪽 위 「인쇄」를 누르면 이 길만 가로 한 장으로 나옵니다. 선생님끼리 방향을 맞추거나 학부모 상담 때 보여 주기 좋습니다. 뒤 칸의 숫자와 책은 약속이 아니라 방향이고, 해마다 아이들의 성장과 반 편성에 맞춰 다시 짭니다.'),
 H('내년 로드맵의 목표는 이렇게 정합니다'),
 P('반마다 「지금」 읽기 수준과 「한 해 끝」 목표가 나오고, 그 사이를 계단처럼 올라가도록 책을 고릅니다. 숫자는 정해 둔 표가 아니라 우리 학생들의 기록에서 나옵니다. 책소개 파일에 MF 레벨이 있으면 Lexile 숫자만 보지 않고 MF 레벨도 함께 봅니다. 올라갈 레벨에 맞는 무게의 책을 고르고, 그 반 기준으로 가장 무거운 책이 마지막에 오게 순서를 잡습니다. 그래서 Lexile 숫자는 높지만 짧고 가벼운 책이 마지막 책으로 나오지 않고, 계단 그림의 Lexile 숫자는 조금 오르내릴 수 있습니다. 반의 읽기 수준 범위를 넘는 책은 MF 레벨이 맞아도 고르지 않습니다. 모든 반에 같은 방식입니다.'),
 TB(('지금', '그 반 학생들의 현재 읽기 수준(Lexile) 가운데 값'),
    ('한 해 끝 · 예상 성장', '학생마다 우리 학원의 작년 실제 성장과 학년별 분포로 한 해 뒤를 예측한 값의 가운데. 기본으로 쓰는 기준입니다.'),
    ('한 해 끝 · 천천히', '우리 학생들의 실제 한 해 성장 가운데 느린 쪽만큼만 올린 목표. 권고가 「천천히」일 때 고릅니다.'),
    ('한 해 끝 · 조금 도전', '예상 성장보다 조금 높게 잡은 목표. 한 해에 250L을 넘겨 올리지는 않습니다.'),
    ('졸업 목표', '어느 반도 기본 설정의 「졸업 목표 읽기 수준」(지금 800L)을 넘겨 잡지 않습니다.'),
    ('점수가 없는 반', '읽기 점수가 아직 없는 반(Star 등)은 지금 바로 윗 레벨 반 아이들의 수준을 한 해 끝 목표로 잡습니다.')),
 P('책 블록을 눌러 「이 책 대신」에서 바꾸거나 ＋로 더할 때, 목록 위의 찾기 칸에 책 이름이나 시리즈를 적으면 바로 찾습니다. 그 아래 레벨 버튼(Star~Uranus, 전체)을 누르면 이 반 수준이 아닌 다른 레벨의 책도 쉬운 책부터 볼 수 있습니다.'),
 P('새 워크북이 있는 책은 블록을 누르면 「이 책은」 카드가 나옵니다. 워크북 Teacher Guide에서 가져온 Big Question, 책 소개, Handle with care(수업 전에 알아 둘 점), Unit 목록을 볼 수 있습니다. 고르는 목록에서는 책 오른쪽의 ⓘ 버튼을 누르면 같은 카드가 그 자리에 펼쳐집니다. 카드 맨 위에는 한 줄 소개와 태그가 있습니다. 태그는 장르(파랑), 주제(초록), 느낌(주황), 대표 활동(회색) 네 묶음이고, 목록의 책 이름 아래에도 장르와 주제 태그가 보입니다. 찾기 칸에 태그(예: 미스터리, 우정)를 적어도 찾습니다.'),
 H('MF 레벨: 책 자체를 보고 매긴 우리 학원 레벨'),
 P('Lexile 숫자만으로는 책의 실제 난이도를 다 알 수 없습니다. 말은 쉬워도 주제가 무겁거나 구조가 복잡한 책이 있고, 숫자는 높아도 그림이 많이 도와주는 책이 있습니다. 그래서 책마다 「Saturn 2」처럼 우리 학원 레벨과 단계를 매겨 둡니다. 계산은 자동이고, 워크북을 만들 때 함께 정리하는 책소개 파일에서 읽어 옵니다. 성적관리 폴더를 연결한 PC에서만 보입니다.'),
 TB(('레벨 알약', 'Mercury, Venus, Mars, Jupiter, Saturn, Uranus 여섯 레벨이고 레벨마다 색이 다릅니다. 옆의 막대는 단계입니다: 1칸 입문, 2칸 중심, 3칸 도전.'),
    ('▲ Lexile보다 어려움 · ▼ Lexile보다 쉬움', 'Lexile 숫자로 보는 것보다 실제로 더 어렵거나 더 쉬운 책에만 붙습니다.'),
    ('MF 레벨과 달라요', '지금 그 책을 쓰는 레벨과 평가가 다르다는 참고 표시입니다. 꼭 바꿔야 한다는 뜻은 아닙니다.'),
    ('평가 전', '아직 평가가 없는 책입니다.'),
    ('최근 쓴 반', '반 이름을 줄여서 보여 줍니다. Mars M은 MM, Jupiter M은 JM, Mercury P3는 MP3이고 칩 색이 레벨 색입니다. 마우스를 올리면 반 이름이 그대로 나옵니다.')),
 P('MF 레벨 표시(예: Saturn 2)에 마우스를 올리거나 누르면 그 자리에서 설명이 나옵니다. 이 레벨이 무엇을 보고 정해지는지, 뒤의 숫자 1 입문 · 2 중심 · 3 도전이 무슨 뜻인지, 수업 반영이나 직접 조정으로 바뀐 값인지 알려 줍니다. 교재 목록, 로드맵, 책 자세히 보기 어디서나 같습니다.'),
 P('교재 목록에서는 「MF 레벨」 열 제목을 누르면 쉬운 책부터 레벨순으로 정렬됩니다. 내년 로드맵에서는 Fiction 책 블록 안에 그 책의 MF 레벨이 함께 적히고, 그 반에 ○ 맞음, ▽ 반보다 낮음, △ 반보다 높음인지 기호로 보여 줍니다. 블록이 좁으면 기호와 레벨만 보이고, 마우스를 올리면 전체가 나옵니다. Uranus로 올라가는 반에는 졸업 목표(Uranus 2 이상 책 두 권 이상)에 닿는지, 몇 권 모자라는지도 한 줄로 나옵니다. 책 사이가 한 번에 3단계 넘게 뛰면 알려 줍니다. 이 기준 숫자들은 워크숍에서 정하는 대로 바뀝니다.'),
 P('책 블록을 누르면 나오는 「이 책은」 카드에는 「왜 이 레벨인가」가 들어 있습니다. Lexile로 본 출발 레벨, 책 무게(주제 무게, 이야기 구조, 배경지식, 분량, 말의 특이성, 그림 도움 여섯 항목의 합), 그래서 정해진 MF 레벨이 차례로 나오고 항목마다 이유가 적혀 있습니다. 「이 책 대신」 목록의 레벨 버튼도 평가가 있는 책은 MF 레벨로 거릅니다.'),
 H('졸업 기준은 MF 레벨로 봅니다'),
 P('책소개 파일에 졸업 목표(예: Uranus 해에 Uranus 2 이상 책 2권)가 들어 있으면, Compass는 졸업을 Lexile 숫자가 아니라 이 목표로 봅니다. Lexile 숫자가 높아도 짧고 가벼운 책이 있어서, 무거운 책을 제대로 끝낸 것이 더 믿을 만한 기준이기 때문입니다. 기본 설정의 「졸업 목표 읽기 수준」(예: 800L)은 없어지지 않고 「참고 Lexile」로 함께 보입니다. 목표 숫자는 책소개 파일에서 읽으므로 파일이 바뀌면 화면도 따라 바뀝니다.'),
 TB(('한 반 로드맵의 「졸업 목표」 칸', 'Uranus로 올라가는 반은 내년 계획에 목표 책이 몇 권 들어 있는지를 알려 줍니다. 그 아래 반은 내년 계획의 무거운 책에서 해마다 한 레벨씩 올라간다고 보고 졸업 해에 어디까지 가는지를 알려 줍니다. 올해 실제로 읽은 책이 지금 레벨보다 가벼웠으면 그것도 적고, 올해 Book Test 평균을 기본 설정의 안정 기준과 견줘서 책을 제대로 끝내고 있는지 함께 봅니다.'),
     ('졸업까지 예상 로드맵의 끝 칸과 인쇄', '졸업 목표가 MF 레벨로 적히고, Lexile 예상은 참고로 작게 나옵니다.'),
     ('전체 지도', '오른쪽 위에서 세로축을 「읽기 수준 (Lexile)」과 「책 레벨 (MF)」로 바꿉니다. MF로 보면 책은 MF 레벨 높이에, 반은 올해 실제로 읽은 책의 가운데 높이에 놓이고, 주황 선이 졸업 목표입니다. 반이 자기 레벨 띠보다 아래에 있으면 그 반이 레벨보다 가벼운 책을 읽고 있다는 뜻입니다.'),
     ('책 추천', 'Uranus로 올라가는 반은 마지막 책들을 졸업 목표 레벨 이상에서 먼저 찾습니다. 그 반의 읽기 수준 범위 안에 그런 책이 모자라면 「책이 n권 모자라요」로 알려 줍니다.')),
 TB(('학생 화면의 원서 Book Test 칸', '「졸업 목표」 줄이 생겼습니다. 그 학생이 Book Test를 안정 기준 이상으로 끝낸 책 가운데 가장 무거운 책과, 목표 레벨까지 몇 단계 남았는지를 알려 줍니다. 「졸업 때 예상」의 800L은 「Lexile 참고선」으로 적힙니다.'),
     ('학생별 졸업 판정과 상태 신호', '「도달 예상」, 「조금 부족」, 「도달 어려움」도 MF 기준으로 정합니다. 그 학생이 Book Test를 안정 기준 이상으로 끝낸 책 가운데 가장 무거운 책에서 출발해, 졸업까지 남은 해마다 한 레벨씩 오른다고 보고 졸업 목표 레벨과 비교합니다. 닿으면 「도달 예상」, 2단계 안쪽으로 모자라면 「조금 부족」, 그보다 더 모자라면 「도달 어려움」입니다. 「지켜봐요」, 「지금 도와요」 같은 학생 상태도 이 판정을 신호로 씁니다. 졸업 해가 되기 전에는 목표 책을 아직 읽지 않은 것이 정상이라, 지금 어느 높이의 책을 제대로 끝내고 있는지를 봅니다.'),
     ('홈과 성적 분석의 읽기 수준 표·그림', '도달 예상 인원과 점의 색은 MF 기준 판정을 따릅니다. 그림의 800L 선은 「Lexile 참고선」으로 남아 있습니다.'),
     ('학부모 리포트', '읽기 수준 문단의 졸업 목표 문장이 「졸업 기준은 Uranus 2 수준 이상의 원서 2권을 Book Test 75% 이상으로 끝내는 것이며, 약 800L은 참고선입니다」처럼 바뀌고, 3쪽 「졸업할 때 이런 모습이 목표입니다」 표에 「원서」 줄이 생겨 그 학생이 제대로 끝낸 가장 높은 책이 나옵니다. 이미 출력해 둔 리포트는 「출력 완료」 그대로이고, 다시 출력할 때부터 새 문구가 들어갑니다.'),
     ('이 반은 맨 위 단계 책도 해볼 만해요', '내년 끝 읽기 수준이 Lexile 참고선을 넘고 Book Test도 안정 기준 이상인 반에는, 한 반 로드맵의 졸업 목표 칸 아래에 맨 위 단계(Uranus 3) 책도 해볼 만하다는 안내와 후보 책이 나옵니다. 목표가 아니라 권하는 정도입니다. 아직 그 정도가 아닌 졸업 해 반은 목표 단계까지만 추천합니다.')),
 N('책소개 파일에 MF 레벨이 없으면 예전처럼 Lexile 졸업 목표만 씁니다. MF 레벨이 매겨진 책을 안정 기준 이상으로 끝낸 기록이 아직 없는 학생은 Lexile 곡선으로 판정합니다.'),
 H('수업 반영과 레벨 직접 조정'),
 P('MF 레벨은 자동으로 계산되고, 필요할 때만 사람이 손댑니다. 확인하거나 승인하는 절차는 없습니다.'),
 TB(('수업 반영', '선생님들이 Logbook에서 Book Test 뒤에 답한 「쉬웠다 / 맞았다 / 어려웠다」를 반마다 모읍니다. 두 반 이상이 어려웠다고 하고 쉬웠다는 반이 없으면 한 단계 올리고, 반대면 한 단계 내립니다. 반이 더 많아도 한 단계까지만 움직이고, 반대 답이 한 반이라도 있으면 움직이지 않습니다. 저장해 두는 값이 아니라 열 때마다 다시 계산합니다.'),
    ('레벨 직접 조정', '「왜 이 레벨인가」 아래의 「레벨 직접 조정」을 누르고 레벨, 단계, 이유 한 줄을 적습니다. 이 값이 다른 것보다 우선합니다. 같은 창의 「시스템 값으로 되돌리기」로 언제든 되돌립니다.'),
    ('두 값 같이 보기', '수업 반영이나 직접 조정으로 레벨이 바뀐 책은 알약 아래에 「수업 반영 · 책 자체 평가 Saturn 3」처럼 원래 평가가 함께 적힙니다. 카드에서는 두 값이 나란히 나옵니다.')),
 N('직접 조정한 값은 성적관리 폴더의 「레슨플래너/책레벨_결정.json」에 저장됩니다. 마스터 엑셀과 책소개 파일은 바뀌지 않습니다.'),
 P('「최근 쓴 반」 칩에 마우스를 올리면 그 책을 쓴 반 전체가 학기별로 나옵니다.'),
 N('Lexile 숫자 옆에는 「미국 2학년 가운데쯤 · 우리 학원 3학년 가운데쯤 · Morris the Moose 정도」처럼 풀어 쓴 설명이 함께 나옵니다. 공식 Lexile이 없는 각색본은 그 책을 쓰는 반 아이들의 수준으로 추정해 「추정」으로 표시합니다.'),
 ST(f'{T("+ 교재 추가")} 를 누르고 제목, 트랙, Lexile 등을 적습니다.', '워크북 상태를 고릅니다: 워크북 없음, 예전 워크북, 새 틀로 만드는 중, 새 틀 완성.', '저장합니다. 있는 책은 줄 끝의 「고치기」로 바꿉니다.'),
 P('「Expanded Reading에서 가져오기」는 추천 도서 목록의 책을 교재로 올릴 때 씁니다.'),
 N('선생님이 Logbook에서 교재를 추가할 때 여기 있는 제목이 제안으로 나옵니다. 새 책을 쓰기 전에 여기에 먼저 넣어 두면 연결이 깔끔합니다.'),
]),
('기본 설정', '판정 기준과 목표 숫자를 바꾸는 곳입니다. 항목마다 값을 고치고 옆의 저장을 누릅니다.', [
 IMG('compass-settings', '기본 설정'),
 TB(('졸업 목표', '목표 시험, 정답률, 읽기 수준'),
    ('단계 기준', '완성, 안정, 다지는 중을 나누는 기준'),
    ('속도 기준', '진도가 느린지 판단하는 기준'),
    ('Uranus 4영역 비중', '영역별 비중'),
    ('반 순서', '화면과 보고서에 반이 나오는 순서'),
    ('육각형 기준', '성적 분석 육각형의 기준'),
    ('Book List 목표', '목표 권수'),
    ('리딩 특강 안내', '리포트에 넣는 안내')),
 W('여기 숫자를 바꾸면 홈의 네 가지 상태와 리포트의 판정이 함께 바뀝니다. 학기 중에는 원장님과 상의한 뒤에 바꾸세요.'),
]),
('문제가 생겼을 때', '자주 만나는 상황과 해결 방법입니다.', [
 FAQ(('지금 쓰는 것이 최신 버전인지 알고 싶습니다.', '왼쪽 위 Compass 이름 아래에 「버전 1.52.0」처럼 적혀 있습니다. 번호 모양은 Logbook과 같지만 번호는 앱마다 따로 올라갑니다. 새로고침하면 항상 최신 버전을 받습니다.'),
     ('방금 다른 사람이 넣은 점수가 안 보입니다.', '위의 「새로고침」을 누르세요. 그래도 없으면 그 컴퓨터의 OneDrive 동기화가 끝났는지 확인하세요.'),
     ('저장이 안 됩니다.', '엑셀 파일이 Excel에서 열려 있으면 닫으세요. 폴더 수정 허용이 풀렸다면 왼쪽 아래 「폴더 바꾸기」로 다시 연결하세요.'),
     ('수업 기록 화면에 어떤 선생님이 안 나옵니다.', '그 선생님이 Logbook을 같은 폴더에 연결했는지, OneDrive 동기화가 됐는지 확인하세요. 파일은 레슨플래너 폴더에 「수업기록_이름.json」으로 있어야 합니다.'),
     ('학생 사진이 안 나옵니다.', '학생 관리의 「학생 사진 짝 맞추기」에서 사진 폴더를 고르세요. 사진 폴더는 컴퓨터마다 한 번씩 골라야 합니다.'),
     ('학생 상태가 이상하게 나옵니다.', '그 학생의 시험 점수와 시작일이 맞는지 확인하세요. 기준 숫자는 「기본 설정」에 있습니다.'),
     ('잘못 저장했습니다.', '엑셀 「변경기록」 탭에서 무엇이 바뀌었는지 볼 수 있습니다. 점수는 다시 입력해 저장하면 됩니다. 크게 잘못됐다면 더 고치지 말고 원장님께 알려 주세요.')),
]),
]
page('logbook', 'Logbook', '항해일지 · 레슨 플래너', '화면마다 무엇을 누르고 어떤 순서로 쓰는지 정리한 사용 설명서입니다. 처음이라면 1장부터, 익숙하다면 목차에서 필요한 장만 보세요.', 'planner', [('compass', 'Compass 메뉴얼'), ('onedrive', 'OneDrive 설정')], LOG)
page('compass', 'Compass', '나침반 · 성적 대시보드', '점수 입력부터 리포트 인쇄, 학기 말 반 편성까지 화면별로 정리한 사용 설명서입니다. 목차에서 필요한 장을 고르세요.', 'dashboard', [('logbook', 'Logbook 메뉴얼'), ('onedrive', 'OneDrive 설정')], COM)

# ───────────────────────── OneDrive ─────────────────────────
A = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
MS = 'https://support.microsoft.com/ko-kr/onedrive/'
ONE = [
('한눈에 보기', 'Logbook과 Compass의 기록은 모두 OneDrive의 「MayFlower 성적관리」 폴더 하나에 들어 있습니다. 이 폴더가 선생님 컴퓨터에 제대로 연결되어 있어야 앱이 움직입니다. 설정은 10분이면 끝나지만, 켜면 안 되는 것이 몇 가지 있습니다.', [
 TB(('학원 컴퓨터', '학원 공용 계정으로 OneDrive에 로그인되어 있습니다. ① <b>바탕 화면·문서·사진 백업이 꺼져 있는지</b> 확인 ② 폴더를 <b>항상 이 장치에 유지</b>로 설정. 이 두 가지만 하면 됩니다(4, 5장).'),
    ('내 계정으로 쓰는 컴퓨터', '집 컴퓨터처럼 개인 계정을 쓰는 곳에서는 먼저 원장님이 공유한 폴더를 내 OneDrive에 <b>바로 가기로 추가</b>합니다(2, 3장). 그다음은 같습니다.'),
    ('하면 안 되는 것', '① <b>바탕 화면·문서·사진 백업</b> 켜기 ② 「모든 사용자」 링크로 공유하기 ③ 폴더를 옮기거나 이름을 바꾸거나 지우기 ④ 학원 컴퓨터에 개인 계정으로 로그인하기')),
 N('메뉴 이름과 위치는 OneDrive 버전에 따라 조금 다를 수 있습니다. 각 장 끝에 Microsoft 공식 안내를 연결해 두었으니 화면이 다르면 그쪽을 보세요.'),
]),
('원장님: 개인 계정에 폴더 공유하기', '학원 컴퓨터는 공용 계정이라 이 단계가 필요 없습니다. 선생님이 집에서 자기 계정으로 쓸 때만, 폴더를 가진 사람이 한 번 해 줍니다.', [
 ST('브라우저에서 OneDrive(onedrive.com)에 로그인합니다.',
    '<b>MayFlower 성적관리</b> 폴더 하나만 고르고 위쪽의 <b>공유</b>를 누릅니다.',
    '선생님의 Microsoft 계정 이메일을 적습니다.',
    '권한을 <b>편집 가능</b>으로 고릅니다. 「보기 가능」이면 앱이 저장하지 못합니다.',
    '<b>공유</b>를 누릅니다.'),
 W('<b>공유하는 것은 이 폴더 하나뿐입니다.</b> 바탕 화면, 문서, 또는 이 폴더를 담고 있는 위 폴더를 공유하면 그 안의 모든 파일이 선생님들 컴퓨터로 내려갑니다. 공유를 누르기 전에 고른 폴더 이름을 한 번 더 확인하세요.'),
 W('링크 범위는 <b>추가된 사용자만</b>(이름을 넣은 사람만)으로 둡니다. 「모든 사용자」 링크는 로그인 없이 누구나 열 수 있고 전달받은 사람도 열 수 있습니다. 학생 정보가 든 폴더에는 쓰지 마세요.'),
 P('선생님이 그만두면 같은 <b>공유</b> 창의 액세스 목록에서 이름 옆의 X로 빼면 됩니다.'),
 P('공식 안내: ' + A(MS + 'share-files-and-folders-in-microsoft-onedrive', 'OneDrive 파일 및 폴더 공유')),
]),
('선생님: 공유 폴더를 내 OneDrive에 추가', '개인 계정으로 쓰는 컴퓨터에서만 필요합니다. 공유를 받았다고 폴더가 컴퓨터에 바로 나타나지는 않습니다. 내 OneDrive에 바로 가기를 추가해야 컴퓨터로 내려옵니다.', [
 ST('브라우저에서 내 계정으로 OneDrive(onedrive.com)에 로그인합니다.',
    '왼쪽에서 <b>공유됨</b>을 누릅니다.',
    '<b>MayFlower 성적관리</b> 폴더를 고르고 위쪽의 <b>내 파일에 바로 가기 추가</b>를 누릅니다. 폴더를 마우스 오른쪽 버튼으로 눌러도 같은 메뉴가 나옵니다.',
    '잠시 뒤 컴퓨터의 OneDrive 폴더 안에 MayFlower 성적관리가 나타납니다.'),
 W('<b>다운로드</b>를 누르면 안 됩니다. 그러면 폴더가 복사본으로 내려와서 다른 선생님의 기록이 보이지 않고 내 기록도 올라가지 않습니다.'),
 N('이 폴더는 원장님의 저장 공간을 쓰기 때문에 내 OneDrive 용량은 줄지 않습니다.'),
 P('공식 안내: ' + A(MS + 'add-shortcuts-to-shared-folders-in-onedrive', 'OneDrive에서 공유 폴더에 바로 가기 추가')),
]),
('컴퓨터에 OneDrive 연결하기', '브라우저에서 추가한 폴더를 컴퓨터의 파일로 내려받는 단계입니다.', [
 H('로그인'),
 ST('Windows에는 OneDrive가 이미 들어 있습니다. 시작 메뉴에서 OneDrive를 찾아 엽니다. Mac은 OneDrive 앱을 설치한 뒤 엽니다.',
    '학원 컴퓨터는 <b>학원 공용 계정</b>으로 로그인합니다. 이미 로그인되어 있다면 건너뜁니다. 개인 컴퓨터는 3장에서 쓴 계정으로 로그인합니다.',
    '설정 중에 「폴더 백업」(바탕 화면, 문서, 사진)을 켜라는 화면이 나오면 <b>모두 끄고</b> 넘어갑니다. 이유는 5장에 있습니다.',
    '파일 탐색기(Mac은 Finder) 왼쪽의 OneDrive를 누르면 MayFlower 성적관리 폴더가 보입니다.'),
 H('폴더를 항상 이 장치에 유지'),
 P('OneDrive는 공간을 아끼려고 파일을 구름에만 두었다가 열 때 내려받기도 합니다. 앱이 쓰는 폴더는 항상 컴퓨터에 있어야 안전합니다.'),
 ST('MayFlower 성적관리 폴더를 마우스 오른쪽 버튼으로 누릅니다.', '<b>항상 이 장치에 유지</b>를 고릅니다.', '폴더 옆 표시가 초록색 원 안의 흰 체크로 바뀌면 끝입니다.'),
 TB(('파란 구름', '온라인에만 있는 파일. 열 때 내려받습니다.'), ('초록 테두리 체크', '이 컴퓨터에 내려받은 파일'), ('초록 원 안 흰 체크', '항상 이 컴퓨터에 두는 파일. 이 폴더는 이 상태여야 합니다.'), ('돌아가는 화살표', '지금 동기화 중')),
 P('공식 안내: ' + A(MS + 'sync-your-computer-s-files-and-folders-with-onedrive', '컴퓨터의 파일 및 폴더를 OneDrive와 동기화') + ', ' + A(MS + 'save-disk-space-with-onedrive-files-on-demand-for-windows', '요청 기반 파일(Windows)') + ', ' + A(MS + 'save-disk-space-with-onedrive-files-on-demand-for-mac', '요청 기반 파일(Mac)')),
]),
('켜면 안 되는 것', '사고는 대부분 여기서 납니다. 한 번씩 꼭 확인해 주세요.', [
 H('바탕 화면·문서·사진 백업'),
 P('OneDrive는 설치할 때와 그 뒤에도 가끔 「폴더를 백업하세요」라고 권합니다. 이것을 켜면 그 컴퓨터의 바탕 화면, 문서, 사진 폴더가 통째로 OneDrive로 올라가고, <b>같은 계정으로 로그인한 모든 컴퓨터의 바탕 화면에 그대로 나타납니다.</b> 학원 컴퓨터는 모두 공용 계정 하나를 쓰기 때문에, 한 대에서만 켜도 모든 교실 컴퓨터의 바탕 화면이 하나로 합쳐집니다. 한 사람이 바탕 화면에서 파일을 지우거나 옮기면 다른 컴퓨터에서도 사라집니다. 예전에 있었던 바탕 화면 사고가 이것입니다.'),
 P('그래서 <b>학원 컴퓨터는 한 대도 빠짐없이</b> 이 백업이 꺼져 있어야 합니다. 새 컴퓨터를 들이거나 OneDrive에 다시 로그인한 날에는 꼭 확인하세요. Windows를 업데이트한 뒤에 다시 권하는 창이 뜨기도 하는데, 그때도 켜지 않습니다.'),
 ST('작업 표시줄(Mac은 메뉴 막대)의 OneDrive 구름 아이콘을 누릅니다.', '톱니바퀴(도움말 및 설정)에서 <b>설정</b>을 엽니다.', '<b>동기화 및 백업</b> 탭에서 <b>백업 관리</b>를 누릅니다.', '바탕 화면, 문서, 사진이 모두 꺼져 있는지 확인합니다. 하나라도 켜져 있으면 혼자 끄지 말고 원장님께 알립니다.'),
 W('이미 켜져 있던 것을 끌 때는 파일을 어디에 둘지 묻습니다. 「OneDrive에만」을 고르면 컴퓨터에서 사라지고, 「내 PC에만」을 고르면 OneDrive에서 사라집니다. 공용 계정에서는 이 선택이 다른 컴퓨터의 바탕 화면에도 영향을 주기 때문에, 끄는 일은 원장님이 파일을 먼저 챙긴 뒤에 합니다.'),
 P('공식 안내: ' + A('https://support.microsoft.com/office/d61a7930-a6fb-4b95-b28a-6552e77c3057', 'OneDrive로 폴더 백업')),
 H('그 밖에 하면 안 되는 것'),
 TB(('폴더 옮기기, 이름 바꾸기', 'MayFlower 성적관리 폴더와 그 안의 폴더, 파일은 자리와 이름을 그대로 둡니다. 옮기면 공유가 풀리거나 앱이 파일을 찾지 못합니다.'),
    ('폴더 지우기', '공유 폴더를 지우면 <b>모든 선생님의 OneDrive에서 함께 지워집니다.</b> 내 컴퓨터에서만 빼고 싶으면 onedrive.com에서 「내 파일에서 바로 가기 제거」를 씁니다.'),
    ('안의 파일 지우기', '파일을 지우면 원장님의 휴지통으로 가고 원장님만 되살릴 수 있습니다.'),
    ('내 폴더를 넣거나 공유하기', '이 폴더 안에 개인 파일을 넣지 않습니다. 넣는 순간 모든 선생님에게 보입니다. 내 바탕 화면이나 문서 폴더를 다른 사람과 공유하지도 않습니다.'),
    ('학원 컴퓨터에 개인 계정 로그인', '학원 컴퓨터의 OneDrive는 공용 계정 그대로 둡니다. 내 계정으로 바꾸거나 추가하면 내 OneDrive 전체가 그 컴퓨터에 내려오고, 공용 계정의 폴더 연결이 끊길 수 있습니다.'),
    ('공용 계정의 OneDrive에 개인 파일 두기', '공용 계정의 OneDrive에 넣은 파일은 모든 학원 컴퓨터에 보입니다. 개인 자료는 넣지 않습니다.'),
    ('엑셀 파일 직접 고치기', '마스터 엑셀 파일은 Compass만 씁니다. Excel에서 열어 저장하면 Compass의 저장과 겹칩니다.')),
]),
('동기화 확인하기', '컴퓨터를 끄기 전, 그리고 다른 곳에서 이어 쓰기 전에 확인합니다.', [
 ST('작업 표시줄(Mac은 메뉴 막대)의 OneDrive 구름 아이콘을 봅니다.', '누르면 「파일이 동기화되었습니다」 또는 「최신 상태」처럼 나옵니다. 화살표가 돌고 있으면 끝날 때까지 기다립니다.', '그 뒤에 컴퓨터를 끄거나 덮습니다.'),
 N('Logbook에서 「저장됨」은 이 컴퓨터의 폴더에 저장됐다는 뜻입니다. 다른 컴퓨터에서 보이려면 OneDrive가 그 파일을 올려야 합니다. 보통 몇 초면 됩니다.'),
 TB(('구름에 빨간 X', '동기화 오류. 아이콘을 눌러 안내를 읽습니다.'), ('구름에 사선', '로그인이 풀렸거나 OneDrive가 꺼진 상태. 다시 로그인합니다.'), ('일시 중지 표시', '동기화가 멈춰 있음. 아이콘을 눌러 다시 시작합니다.')),
]),
('문제가 생겼을 때', '', [
 FAQ(('모든 컴퓨터의 바탕 화면이 똑같아졌습니다.', '어느 컴퓨터에서 바탕 화면 백업이 켜진 것입니다. 바탕 화면의 파일을 지우거나 정리하지 말고 바로 원장님께 알려 주세요. 지우면 다른 컴퓨터에서도 지워집니다.'),
     ('공유됨에 폴더가 안 보입니다.', '개인 계정으로 쓸 때의 경우입니다. 원장님이 공유한 이메일과 지금 로그인한 계정이 같은지 확인하세요. 다른 계정이면 그 계정으로 다시 공유해 달라고 하세요.'),
     ('컴퓨터에 폴더가 안 나타납니다.', '학원 컴퓨터라면 OneDrive가 공용 계정으로 로그인되어 있는지 확인하세요. 개인 컴퓨터라면 3장의 「내 파일에 바로 가기 추가」를 했는지 보세요. 몇 분 걸릴 수 있습니다.'),
     ('폴더가 아니라 인터넷 바로 가기 파일로 보입니다.', 'OneDrive 쪽 문제로 가끔 생깁니다. 저절로 폴더로 바뀔 때까지 기다리거나 원장님께 알려 주세요. 그동안은 앱을 연결할 수 없습니다.'),
     ('파일 이름 뒤에 컴퓨터 이름이나 날짜가 붙은 사본이 생겼습니다.', '두 곳에서 동시에 같은 파일을 고쳤다는 뜻입니다. 지우지 말고 원장님께 알려 주세요. Logbook은 다음에 열 때 사본을 합칠지 물어봅니다.'),
     ('앱에서 폴더를 고를 때 수정 허용을 못 누르겠습니다.', '공유 권한이 「보기 가능」일 수 있습니다. 원장님께 「편집 가능」으로 바꿔 달라고 하세요.')),
 P('공식 안내: ' + A(MS + 'fix-onedrive-sync-problems-on-mac', 'Mac에서 OneDrive 동기화 문제 해결') + ', ' + A(MS + 'how-to-access-onedrive-settings', 'OneDrive 설정에 액세스하는 방법')),
]),
]
page('onedrive', 'OneDrive', 'ONEDRIVE · 폴더 연결', '학원 폴더를 내 컴퓨터에 안전하게 연결하는 방법과, 켜면 안 되는 설정을 정리했습니다. 학원 컴퓨터는 4장과 5장만 보면 됩니다.', 'planner', [('logbook', 'Logbook 메뉴얼'), ('compass', 'Compass 메뉴얼')], ONE, title='OneDrive 설정 가이드', btn=('../', '설치 가이드로 →'), icon='../../icon-512.png')
