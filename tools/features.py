#!/usr/bin/env python3
"""Writes the two feature-guide pages (Logbook, Compass). Screenshots in shots/ use made-up names and scores."""
import sys, os
out = sys.argv[1]
CSS = '''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:24px}
body{margin:0;font-family:"Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;color:#0B2A45;background:#F4F9FD;-webkit-font-smoothing:antialiased;line-height:1.7}
.hero{color:#fff;background:radial-gradient(900px 420px at 80% -20%,#2B8FD6 0,rgba(43,143,214,0) 60%),linear-gradient(165deg,#0A2038,#0F3D6B 60%,#0F75BC);padding:26px 0 70px}
.wrap{width:min(1120px,90vw);margin:0 auto}
.top{display:flex;align-items:center;gap:12px;font-weight:700}.top img{width:44px;height:44px;border-radius:12px;background:#fff;padding:4px}.top a{color:#fff;text-decoration:none;opacity:.9}
.top .r{margin-left:auto;display:flex;gap:8px}.top .r a{font-size:14px;padding:9px 16px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25)}
.hh{display:flex;align-items:center;gap:26px;margin-top:46px}.hh img{width:112px;height:112px;border-radius:26px;box-shadow:0 18px 40px rgba(4,20,40,.45)}
.k{font-size:12px;letter-spacing:.22em;font-weight:700;color:#FF9A73}
h1{font-size:clamp(34px,5vw,54px);letter-spacing:-.03em;line-height:1.1;margin:6px 0 10px;font-weight:800}
.lead{color:#CFE6F6;font-size:17.5px;margin:0;max-width:38em}
.btn{display:inline-flex;align-items:center;gap:8px;padding:13px 22px;border-radius:14px;font-weight:700;text-decoration:none;font-size:16px;background:#F1592A;color:#fff;box-shadow:0 10px 24px rgba(241,89,42,.35);margin-top:22px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:-24px 0 0;position:relative}
.chips a{text-decoration:none;font-weight:700;font-size:14px;color:#0F75BC;background:#fff;padding:10px 16px;border-radius:999px;box-shadow:0 8px 20px rgba(11,42,69,.12)}.chips a b{color:#F1592A;margin-right:6px}
.f{display:grid;grid-template-columns:.8fr 1.2fr;gap:44px;align-items:center;padding:64px 0;border-bottom:1px solid #E1ECF4}.f:nth-of-type(even){grid-template-columns:1.2fr .8fr}.f:nth-of-type(even) .tx{order:2}
.f.tall{grid-template-columns:1fr 1fr}.f.tall .sh{max-width:440px;justify-self:center}
.n{font-size:44px;font-weight:800;letter-spacing:-.04em;background:linear-gradient(135deg,#29A8E0,#0F75BC);-webkit-background-clip:text;background-clip:text;color:transparent;line-height:1}
h2{font-size:28px;letter-spacing:-.02em;margin:10px 0 10px;line-height:1.3}.tx p{margin:0 0 14px;color:#4A6076;font-size:16px}
.tx ul{margin:0;padding:0;list-style:none}.tx li{position:relative;padding:7px 0 7px 30px;color:#33495E;font-size:15.5px}
.tx li:before{content:"";position:absolute;left:4px;top:15px;width:12px;height:7px;border-left:3px solid #F1592A;border-bottom:3px solid #F1592A;transform:rotate(-45deg)}
b{color:#0B2A45}.tag{display:inline-block;font-size:13px;font-weight:700;padding:2px 9px;border-radius:8px;background:#EAF6FD;color:#0F75BC}
.sh{display:block;border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 24px 60px rgba(11,42,69,.18),0 0 0 1px rgba(11,42,69,.06);transition:transform .2s}.sh:hover{transform:translateY(-4px)}
.sh i{display:flex;gap:6px;padding:10px 12px;background:#EEF4F9}.sh i s{width:10px;height:10px;border-radius:50%;background:#C9D6E2}
.sh img{display:block;width:100%}
.end{margin:60px 0 30px;border-radius:26px;padding:38px 40px;color:#fff;background:linear-gradient(160deg,#0F3D6B,#0A2038);display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
.end h3{margin:0 0 4px;font-size:24px}.end p{margin:0;color:#B9D6EA}.end .btn{margin:0}.end .g{background:rgba(255,255,255,.12);box-shadow:none;border:1px solid rgba(255,255,255,.25)}
.note{color:#7B8FA3;font-size:13.5px;padding-bottom:50px}
@media(max-width:860px){.f,.f:nth-of-type(even),.f.tall{grid-template-columns:1fr;gap:22px;padding:44px 0}.f:nth-of-type(even) .tx{order:0}.hh img{width:80px;height:80px}}
@media print{.hero{color:#000;background:none;padding:0}.lead{color:#333}.chips,.btn,.top .r{display:none}.f{break-inside:avoid;padding:24px 0}}'''
def page(slug, name, kicker, lead, icon, app, other, feats):
    chips = ''.join(f'<a href="#f{i+1}"><b>{i+1:02d}</b>{f[0]}</a>' for i, f in enumerate(feats))
    secs = ''
    for i, (short, title, body, items, shot, tall) in enumerate(feats):
        lis = ''.join(f'<li>{x}</li>' for x in items)
        img = f'<a class="sh" href="../../shots/{shot}.jpg" target="_blank" rel="noopener"><i><s></s><s></s><s></s></i><img loading="lazy" src="../../shots/{shot}.jpg" alt="{title}"></a>'
        tx = f'<div class="tx"><div class="n">{i+1:02d}</div><h2>{title}</h2><p>{body}</p><ul>{lis}</ul></div>'
        secs += f'<section class="f{" tall" if tall else ""}" id="f{i+1}">{tx}{img}</section>'
    html = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>{name} 기능 가이드</title><link rel="icon" href="../../{app}/icon-192.png"><meta name="theme-color" content="#0B2A45">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>{CSS}</style></head><body>
<header class="hero"><div class="wrap">
<div class="top"><img src="../../icon-192.png" alt=""><a href="../../">MayFlower English</a><span class="r"><a href="../">설치 가이드</a><a href="../{other[0]}/">{other[1]} 기능</a><a href="../../">← 첫 화면</a></span></div>
<div class="hh"><img src="../../{app}/icon-512.png" alt=""><div><div class="k">{kicker}</div><h1>{name}</h1><p class="lead">{lead}</p></div></div>
<a class="btn" href="../../{app}/">{name} 열기 →</a>
</div></header>
<div class="wrap"><div class="chips">{chips}</div>
{secs}
<div class="end"><div><h3>이제 직접 써 볼까요?</h3><p>처음이라면 설치 가이드부터 보세요. 10분이면 끝납니다.</p></div><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn g" href="../">설치 가이드</a><a class="btn" href="../../{app}/">{name} 열기 →</a></div></div>
<p class="note">화면 속 학생 이름과 점수는 설명을 위해 지어낸 것입니다. 그림을 누르면 크게 볼 수 있습니다.</p>
</div></body></html>'''
    d = f'{out}/guide/{slug}'; os.makedirs(d, exist_ok=True); open(f'{d}/index.html', 'w', encoding='utf8').write(html)
T = lambda s: f'<span class="tag">{s}</span>'
page('logbook', 'Logbook', '항해일지 · 레슨 플래너', '매 수업을 적는 항해일지입니다. 출석과 숙제, Lesson plan, 시험 점수, 인쇄물까지 수업 한 시간에 필요한 것이 한 화면에 있습니다.', 'planner', 'planner', ('compass', 'Compass'), [
 ('Today', '오늘의 항해가 한눈에', '위쪽 물결 위의 점 하나가 수업 하나입니다. 기록을 마친 반은 체크로 바뀌고, 배가 지금 고른 반으로 이동합니다.',
  ['오늘 수업할 반이 시간 순서대로 나옵니다', '‹ › 로 다른 날짜로 이동합니다', '반마다 출석 인원과 숙제 완료율이 고리로 보입니다'], 'logbook-today', 0),
 ('출석 · 숙제', '출석과 숙제는 누르기만', '학생 줄에서 출석과 숙제 칸을 누르면 상태가 바뀝니다. 모두 왔으면 버튼 하나로 끝납니다.',
  ['<b>전원 출석으로 기록</b> 후 지각과 결석만 바꿉니다', '숙제는 다 함, 일부, 안 함으로 표시합니다', '학생마다 짧은 메모를 남길 수 있습니다', '결석한 학생은 Absentee Note 대상으로 자동 등록됩니다'], 'logbook-attendance', 0),
 ('Lesson plan', 'Lesson plan은 이미 채워져 있습니다', '워크북 교재는 Unit과 Lesson에 맞는 계획이 자동으로 들어옵니다. 고칠 곳만 고치면 됩니다.',
  ['Aim, Do Now, 단계별 시간이 한 줄씩 정리됩니다', '시간 막대로 수업 50분이 어떻게 나뉘는지 보입니다', '직접 쓸 때는 메모장처럼 Enter와 Tab으로 씁니다', '지난 수업 계획을 그대로 가져올 수 있습니다'], 'logbook-plan', 0),
 ('Homework', '숙제는 Homework Sheet에서 불러오기', '학원 Homework Sheet 파일에서 그 반의 숙제를 불러와 날짜별로 깔끔하게 보여 줍니다.',
  ['<b>Homework to check</b>: 지난 수업에 낸 숙제', '<b>Homework to assign</b>: 오늘 낼 숙제', '원본 파일이 바뀌면 다시 불러오면 됩니다'], 'logbook-homework', 0),
 ('Quiz · Book Test', '시험 점수도 그 자리에서', f'{T("+ Quiz")} 또는 {T("+ Book Test")} 를 누르면 학생 줄 옆에 점수 칸이 생깁니다.',
  ['Book Test는 영역별 점수를 넣으면 합계가 자동으로 나옵니다', 'Quiz는 통과 점수와 재시험 점수를 함께 적습니다', '입력한 Book Test는 Compass에서 성적으로 가져갑니다'], 'logbook-booktest', 0),
 ('Week', '한 주를 미리 계획', '월수금 반과 화목 반이 따로 나오고, 칸마다 기록됨, 계획됨, 계획 없음이 표시됩니다.',
  ['<b>워크북 차시로 빈 칸 채우기</b>로 앞으로의 수업을 한 번에 계획합니다', '<b>이 주 계획 인쇄</b>로 인수인계용 계획서를 뽑습니다'], 'logbook-week', 0),
 ('Print', '출석부와 Absentee Note 인쇄', '학원 양식 그대로 인쇄됩니다. 결석생 노트는 아직 안 뽑은 것만 모아 보여 줍니다.',
  ['Absentee Note: 확인할 숙제와 수업에서 한 내용이 체크리스트로 들어갑니다', '출석부: 2주 또는 4주, 출석만, 숙제만, 둘 다 중에서 고릅니다', '월수금 반과 화목 반은 따로 인쇄됩니다'], 'logbook-print', 0),
 ('Classes', '반과 교재 관리', '요일, 시간, 과목, 교재를 정합니다. 학생 명단은 학원 명단에서 가져옵니다.',
  ['교재 진도를 Chapter나 Unit 단위로 올립니다', '책을 다 끝내면 <b>교재 마침</b>을 누릅니다', '학생별 최근 출석과 숙제가 점으로 보입니다'], 'logbook-classes', 0),
])
page('compass', 'Compass', '나침반 · 성적 대시보드', '학생이 어디쯤 왔고 어디로 가야 할지 알려 주는 나침반입니다. 시험 성적과 모든 선생님의 수업 기록이 한곳에 모입니다.', 'dashboard', 'dashboard', ('logbook', 'Logbook'), [
 ('홈', '학원 전체가 한 문장으로', '재원생 중 몇 명이 잘 가고 있고, 몇 명을 지켜봐야 하고, 몇 명을 지금 도와야 하는지 첫 화면에서 알려 줍니다.',
  ['오늘 챙길 학생이 이유와 함께 나옵니다', '자주 하는 일(점수 입력, 상담, 리포트)로 바로 갑니다', '위쪽 검색창에서 학생, 반, 화면을 찾습니다'], 'compass-home', 0),
 ('성적 분석', '레벨과 반의 강점과 약점', '레벨별 육각형 그래프로 듣기, 읽기, 쓰기 같은 영역의 균형을 봅니다. 레벨을 누르면 반으로, 반을 누르면 학생으로 내려갑니다.',
  ['레벨 평균과 반 평균을 비교합니다', '분석 표를 엑셀로 내보낼 수 있습니다'], 'compass-analysis', 0),
 ('학생 창', '학생 한 명의 모든 것', '학생을 누르면 옆에서 창이 열립니다. 시험 결과, 반 안에서의 위치, 졸업 목표까지의 예상 곡선이 한 장에 있습니다.',
  ['영역별 점수를 반 평균과 나란히 봅니다', '상담 기록과 담임 코멘트를 남깁니다', '담임 코멘트는 <b>Claude로 초안 만들기</b>로 시작할 수 있습니다'], 'compass-student', 1),
 ('시험 기록', 'Book Test로 보는 강점과 약점', 'Logbook에서 입력한 Book Test의 영역별 점수가 그대로 이어집니다. Words, Reading check, Writing 가운데 어디가 강하고 약한지 보입니다.',
  ['반 친구들 평균과 비교한 막대', '가장 강한 영역과 약한 영역을 문장으로 요약', 'Quiz 평균, 통과 미달, 재시험 횟수'], 'compass-tests', 1),
 ('수업 기록', '모든 선생님의 Logbook이 모이는 곳', '선생님들이 Logbook에 적은 출석과 숙제가 반별, 학생별 수업 성실도로 정리됩니다.',
  ['최근 4주 출석률과 숙제율을 과목별로 봅니다', '여러 선생님이 가르치는 반도 한 표에 모입니다', '각 선생님 파일이 언제 마지막으로 저장됐는지 보입니다'], 'compass-diligence', 0),
 ('성적에 추가', '플래너 점수를 성적으로', 'Logbook에서 본 Book Test가 목록에 뜨면 <b>성적에 추가</b>를 눌러 성적표에 넣습니다. 자동으로 들어가지 않고, 확인한 뒤에만 들어갑니다.',
  ['영역별 점수는 메모에 함께 남습니다', '이미 스캔으로 입력된 시험은 건드리지 않습니다', '다 끝낸 교재는 <b>기록에 추가</b>로 반 교재 기록에 넣습니다'], 'compass-booktest', 0),
])
print('features built')
