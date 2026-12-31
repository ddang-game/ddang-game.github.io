# -*- coding: utf-8 -*-
"""24일차 영상(23일차 결과). python3 d22.py info | preview | scene N"""
import sys, os, json, math
sys.path.insert(0, os.path.expanduser('~/land/kit'))
from kit import *
import kit
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
TM = json.load(open(P('times.json')))
NS = 9
NLEN = [wav_len(P('s%d.wav' % i)) for i in range(1, NS + 1)]
LEAD, TAIL = 0.25, 0.35
DUR = [round((LEAD + n + TAIL) * FPS) / FPS for n in NLEN]
DUR[-1] += 1.0
st, g, LAND = load_state(P('cur.json'))
S = BOARD[0]
DAY = st['day']
HIST = st['history'][-1]; PH = st['history'][-2]
assert PH['day'] == DAY - 1
pg, PLAND = decode_grid(PH['grid'], S)
NAME = {p['id']: p['name'] for p in st['players']}
ID = {v: k for k, v in NAME.items()}
PDIR = HIST['direction']
CELLS = {c: color_of(o) for o, cs in LAND.items() for c in cs}
PCELLS = {c: color_of(o) for o, cs in PLAND.items() for c in cs}
GROW = {o: sorted(set(LAND[o]) - set(PLAND.get(o, []))) for o in LAND if o in PLAND and set(LAND[o]) - set(PLAND[o])}
NGROW = sum(1 for o in GROW if len(LAND[o]) > len(PLAND[o]))
RANK = sorted(LAND, key=lambda o: (-len(LAND[o]), o))
TOP = len(LAND[RANK[0]])
WV = window({o: cs for o, cs in LAND.items() if len(cs) > 100})
WIDE = window(LAND)
FULL = View(0, 0, S)
OFF = st.get('expanded', {}).get('offset', 200); OLD = st.get('expanded', {}).get('from', 100)
def took(w, l=None): return [c for c in LAND[w] if pg[c[1] * S + c[0]] not in (None, w) and (l is None or pg[c[1] * S + c[0]] == l)]
HA = RANK[0]
KY, CH, SI, BB, TX, AR, SE, ZZ, KIM = [ID[n] for n in ('kyungvely_96', '99_ch4n', 'si_wox3', 'bb_bobbobdilala', 'txe_jexng._.12', '2diet_ari2', 'seulmin7303', 'zzi._.eunee', 'kim_ji.hwan')]
PRANK = sorted(PLAND, key=lambda o: (-len(PLAND[o]), o))
def rk(o, R=None): return (R or RANK).index(o) + 1
def gain(o): return sum(len(took(o, l)) for l in PLAND if l != o)
SP = ID['sppppio']
NEWS = [ID['zkxvrn'], ID['e_miinnn_e']]
CIN, COUT = (284, 214), (214, 284)
BAE = ID['bae_da_heen_0122']
def lostby(o): return sum(len(took(w, o)) for w in LAND if w != o)
MLAND = LAND; MCELLS = CELLS
JG = ID['jangeunu33']
HIT = sorted([o for o in LAND if o != HA and took(o, HA)], key=lambda o: -len(took(o, HA)))
HLOST = sum(len(took(o, HA)) for o in HIT)
CLUB = [o for o in RANK if len(LAND[o]) >= 1000]
NEWCLUB = [o for o in CLUB if len(PLAND.get(o, [])) < 1000]

def _best():
    m = 0
    for h in st['history'][:-1]:
        w = {}
        for e in h.get('events', []):
            if e.get('type') == 'capture': w[e['winner']] = w.get(e['winner'], 0) + e['cells']
        if w: m = max(m, max(w.values()))
    return m
_pb = _best()
BEST = ('하루에 따먹은 칸 수 최고 기록!', 'Most squares taken in one day so far!') if gain(KY) > _pb else ('하루에 %d칸을 따먹었어' % gain(KY), 'Took %d squares in a single day' % gain(KY))
BESTPREV = _pb
DECIDER = TM.get('decider')
DIRS = {'U': ('위', '위쪽', 'up', 0, -1), 'D': ('아래', '아래쪽', 'down', 0, 1), 'L': ('왼쪽', '왼쪽', 'left', -1, 0), 'R': ('오른쪽', '오른쪽', 'right', 1, 0)}
DIRK = TM['dir']
DJ = '로' if PDIR in 'UD' else '으로'
DKO, DKO2, DEN, DX, DY = DIRS[DIRK]
DJ = '로' if PDIR in 'UD' else '으로'
def gained(o): return len(LAND[o]) - len(PLAND[o])
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 %d까지, 숫자 하나만 써줘!" % S, "New here? Just comment one number, 1 to %d!" % S, TM['s0b'])],
    [("%d일차 결과! 다들 %s%s 넓혔어." % (DAY, DIRS[PDIR][0], DJ), "Day %d results: everyone pushed %s." % (DAY, DIRS[PDIR][2]), 0), ("1등은 처음으로 3,000칸을 넘었어!", "First place passed 3,000 squares for the first time!", TM['s1b'])],
    [("새 참가자가 두 명 들어왔어!", "Two new players joined!", 0), ("땅 주인은 이제 %d명이야." % len(LAND), "That makes %d landowners." % len(LAND), TM['c1'])],
    [("이 땅은 딱 한 칸만 넓혀서 동굴에 도착했어.", "This land grew just one square and reached a cave.", 0), ("반대편 동굴로 땅이 이어졌어!", "Now it continues from the cave on the other side!", TM['c3'])],
    [("이 땅은 2,000칸을 넘어서,", "This land passed 2,000 squares", 0), ("지주 2,000 패치를 받았어!", "and earned the Landlord 2,000 badge!", TM['c4'])],
    [("어제 %d등은 숫자를 안 적은 날 %d칸을 따먹혀서," % (rk(KY, PRANK), lostby(KY)), "Yesterday's #%d skipped a day, lost %d squares" % (rk(KY, PRANK), lostby(KY)), 0), ("%d등이 됐어." % rk(KY), "and fell to #%d." % rk(KY), TM['c5'])],
    [("이 땅은 %d칸을 따먹고," % gain(AR), "This land took %d squares" % gain(AR), 0), ("%d등에서 %d등이 됐어!" % (rk(AR, PRANK), rk(AR)), "and climbed from #%d to #%d!" % (rk(AR, PRANK), rk(AR)), TM['c6'])],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0), ("이번에는 운영자가 정했어!", "This time the host picked it!", TM['dc'])],
    [("땅이 있는 사람은 1부터 10까지!", "Have land? Comment 1 to 10!", 0), ("그리고 팔로우해야 땅이 유지돼!", "And follow us to keep your land!", TM['ob'])],
]

def grown(k, only=None, P_=None, L_=None, PC=None, dirn=None):
    P_ = PLAND if P_ is None else P_; L_ = LAND if L_ is None else L_; dirn = dirn or PDIR
    cells = dict(PCELLS if PC is None else PC)
    AX = 0 if dirn in 'LR' else 1
    for o in L_:
        if o not in P_ or (only is not None and o != only): continue
        cs = sorted(set(L_[o]) - set(P_[o]))
        if not cs: continue
        col = color_of(o); ys = sorted(set(c[AX] for c in cs), reverse=dirn in 'LU')
        full = len(ys) * k; n = int(full + 1e-6); fr = full - n
        for c in cs:
            j = ys.index(c[AX])
            if j < n: cells[c] = col
            elif j == n and fr > 0: cells[c] = mix(cells.get(c, EMPTY), col, fr)
    return cells
def ring(d, v, c, t, col=None):
    cx, cy = v.px(c[0] + 0.5, c[1] + 0.5); r = 30 + 10 * math.sin(t * 7)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col or INK, width=8)
    text_c(d, (cx, cy - 2), '?', F('Black', 34), col or INK)
def box(cs): xs = [c[0] for c in cs]; ys = [c[1] for c in cs]; return min(xs), min(ys), max(xs) + 1, max(ys) + 1
def zoom_to(cs, span):
    x0, y0, x1, y1 = box(cs)
    return View(clamp((x0 + x1) / 2 - span / 2, 0, S - span), clamp((y0 + y1) / 2 - span / 2, 0, S - span), span)
def below(d, t, a, ko, en, fill=INK, size=58):
    kk = prog(t, a, a + 0.35)
    pill(d, W / 2, BELOW + 30, ko, fill, J(size), kk)
    text_c(d, (W / 2, BELOW + 104), en, F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))

def s0(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s0b']
    jheader(d, '댓글 참여 게임 · Comment game', '땅따먹기 할 사람?', 0.0, t)
    draw_map(img, WV, {p: mix(c, EMPTY, 0.45) for p, c in CELLS.items()}, vault_pulse=(t * 0.9) % 1.0, cave_pulse=(t * 0.9 + 0.5) % 1.0)
    wob = 1 + 0.03 * math.sin(t * 7)
    pill(d, W / 2, MAP_Y + 150, '처음 온 사람은', INK, J(70), prog(t, T2 - 0.1, T2 + 0.25))
    pill(d, W / 2, MAP_Y + 330, '댓글에 숫자 하나!', ACCENT, J(104 * wob), prog(t, T2 + 0.5, T2 + 0.85))
    EX = ['340', '77', '462', '500', '145', '288', '21', '395', '9']
    ek = prog(t, T2 + 0.9, T2 + 1.2)
    if ek > 0:
        tt = max(0, t - T2 - 0.9); j = int(tt / 0.42); ph = (tt % 0.42) / 0.42
        pill(d, W / 2, MAP_Y + 540, '예)  ' + EX[j % len(EX)], PANEL, J(96 * (1 + 0.10 * (1 - clamp(ph / 0.3)))), ek, fg=INK)
    pill(d, W / 2, MAP_Y + 690, '1부터 %d까지 아무 숫자나' % S, PANEL, J(48), prog(t, T2 + 1.1, T2 + 1.4), fg=MUTED)
    below(d, t, T2 + 0.6, '그 줄에 내 땅이 생겨', 'New here? Comment one number, 1 to %d' % S)
    return img

def s1(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s1b']
    if t < T2: jheader(d, '%d일차 결과 · Day %d' % (DAY, DAY), '다들 %s%s!' % (DIRS[PDIR][0], '로' if PDIR in 'UD' else '으로'), 0.0, t)
    else: jheader(d, '지금 1등 · First place', '3,000칸 돌파, %s칸!' % format(TOP, ','), T2, t)
    draw_map(img, WV, grown(ease(prog(t, 0.5, 2.0)), L_=MLAND))
    kk = prog(t, 1.7, 2.0)
    if kk > 0 and t < T2:
        for o in MLAND:
            if o not in PLAND: continue
            n = len(MLAND[o]) - len(PLAND[o])
            if abs(n) < 400: continue
            cs = MLAND[o]
            cx, cy = WV.px(sum(c[0] for c in cs) / len(cs) + 0.5, sum(c[1] for c in cs) / len(cs) + 0.5)
            text_c(d, (cx, cy), '%+d' % n, J(46 * pop(kk)), PANEL)
    k2 = prog(t, T2, T2 + 0.35)
    if k2 > 0:
        x0, y0, x1, y1 = box(LAND[RANK[0]])
        cx, cy = WV.px(x0, y1)
        tag(d, cx - 26, cy - 60, '1등 @%s  %s칸' % (NAME[RANK[0]], format(TOP, ',')), k2, 1, F('Bold', 38), fill=ACCENT)
    kk = prog(t, 0.4, 0.7)
    pill(d, W / 2, BELOW + 30, '어제 방향  %s' % DIRS[PDIR][0], ACCENT, J(60), kk)
    text_c(d, (W / 2, BELOW + 104), '%d players grew their land' % NGROW, F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
    return img

def eat(t, who, h1, h2, T2, span, focus, tagof, boxes, bl):
    img = new_frame(); d = ImageDraw.Draw(img)
    if t < T2: jheader(d, h1[0], h1[1], 0.0, t)
    else: jheader(d, h2[0], h2[1], T2, t)
    v = lerp_view(WV, zoom_to(focus, span), ease(prog(t, 0.05, 0.8)))
    k = ease(prog(t, 0.9, 2.0))
    cells = grown(k, only=who)
    if k >= 1:
        pr = 0.5 + 0.5 * math.sin(t * 9)
        for cs, lab, dy in boxes:
            for c in cs: cells[c] = mix(cells.get(c, EMPTY), PANEL, 0.3 * pr)
    draw_map(img, v, cells)
    x0, y0, x1, y1 = box(LAND[tagof])
    cx, cy = v.px(x0, y1)
    cx = clamp(cx + 20, MAP_X + 20, MAP_X + MAP_S - 520); cy = clamp(cy - 60, MAP_Y + 60, MAP_Y + MAP_S - 40)
    tag(d, cx, cy, '@%s  %s칸 → %s칸' % (NAME[tagof], format(len(PLAND[tagof]), ','), format(len(LAND[tagof]), ',')), prog(t, 0.5, 0.8), 1, F('Bold', 36))
    for j, (cs, lab, dy) in enumerate(boxes):
        kk = prog(t, 2.0 + 0.3 * j, 2.3 + 0.3 * j)
        if kk <= 0 or not cs: continue
        qx0, qy0, qx1, qy1 = box(cs); qa = v.px(qx0, qy0); qb = v.px(qx1, qy1)
        d.rounded_rectangle((qa[0] - 5, qa[1] - 5, qb[0] + 5, qb[1] + 5), 8, outline=INK, width=5)
        tx = clamp(qa[0] + 10, MAP_X + 20, MAP_X + MAP_S - 460); ty = clamp((qa[1] - 44) if dy < 0 else (qb[1] + 44), MAP_Y + 50, MAP_Y + MAP_S - 40)
        tag(d, tx, ty, lab, kk, 1, F('Bold', 34), fill=ACCENT)
    below(d, t, 1.2, bl[0], bl[1])
    return img

def s2(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['c1']
    if t < T2: jheader(d, '새 참가자 · New players', '두 명이 들어왔어!', 0.0, t)
    else: jheader(d, '땅 주인 · Landowners', '이제 %d명!' % len(LAND), T2, t)
    v = lerp_view(WV, WIDE, ease(prog(t, 0.1, 0.9)))
    draw_map(img, v, {p: mix(c, EMPTY, 0.45) for p, c in CELLS.items()}, show_special=False)
    for j, o in enumerate(NEWS):
        c = LAND[o][0]; kk = prog(t, 0.9 + 0.3 * j, 1.2 + 0.3 * j)
        if kk <= 0: continue
        cx, cy = v.px(c[0] + 0.5, c[1] + 0.5); r = 28 + 9 * math.sin(t * 7 + j)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ACCENT, width=8)
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=color_of(o), outline=INK, width=3)
        ty = cy + {'zkxvrn': 66, 'e_miinnn_e': -66, '1esxnoo': 66, 'choijihwan16': -66, 'gayul886fgs': 66, 'pastel_kanna': -132}.get(NAME[o], 66)
        tag(d, clamp(cx - 150, MAP_X + 20, MAP_X + MAP_S - 340), clamp(ty, MAP_Y + 60, MAP_Y + MAP_S - 40), '@%s' % NAME[o], kk, 1, F('Bold', 34), fill=ACCENT)
    below(d, t, 0.6, '숫자 하나면 누구나 들어와', 'Anyone can join with one number, 1 to %d' % S)
    return img

def s3(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['c3']
    if t < T2: jheader(d, '동굴 발동 · Cave', '한 칸으로 동굴 도착!', 0.0, t)
    else: jheader(d, '동굴 발동 · Cave', '반대편으로 이어졌어!', T2, t)
    v = lerp_view(WV, zoom_to([CIN, COUT, (200, 200), (300, 300)], 130), ease(prog(t, 0.05, 0.8)))
    cells = {p: mix(c, EMPTY, 0.55) for p, c in CELLS.items()}
    for c in LAND[BB]: cells[c] = color_of(BB)
    draw_map(img, v, cells, show_special=False)
    for j, (c, lab, t0) in enumerate(((CIN, '동굴 입구', 0.9), (COUT, '반대편 동굴', T2))):
        kk = prog(t, t0, t0 + 0.35)
        if kk <= 0: continue
        cx, cy = v.px(c[0] + 0.5, c[1] + 0.5); r = 30 + 9 * math.sin(t * 7 + j)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=INK, width=8)
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=INK)
        tag(d, clamp(cx - 110, MAP_X + 20, MAP_X + MAP_S - 300), cy + (-70 if j == 0 else 70), lab, kk, 1, F('Bold', 36), fill=ACCENT)
    k2 = prog(t, T2 - 0.5, T2 + 0.2)
    if k2 > 0:
        a_ = v.px(CIN[0] + 0.5, CIN[1] + 0.5); b_ = v.px(COUT[0] + 0.5, COUT[1] + 0.5); e = ease(k2)
        for q in range(0, int(40 * e)):
            f = q / 40.0
            if q % 2 == 0: d.ellipse((a_[0] + (b_[0] - a_[0]) * f - 6, a_[1] + (b_[1] - a_[1]) * f - 6, a_[0] + (b_[0] - a_[0]) * f + 6, a_[1] + (b_[1] - a_[1]) * f + 6), fill=INK)
    tag(d, MAP_X + 30, MAP_Y + 70, '@%s  숫자 1' % NAME[BB], prog(t, 0.5, 0.8), 1, F('Bold', 38))
    below(d, t, 1.2, '동굴에 딱 도착하면 반대편으로 이어져', 'Land exactly on a cave and you come out the other side')
    return img

def s3t(t):
    return eat(t, TX, ('지주 패치 · Landlord badge', '2,000칸 돌파!'), ('지주 패치 · Landlord badge', '지주 2,000!'), LEAD + TM['c4'], 170, LAND[TX], TX, [], ('@%s 는 %d칸, 지주 300' % (NAME[BAE], len(LAND[BAE])), '@%s reached %d squares: Landlord 300' % (NAME[BAE], len(LAND[BAE]))))

def s3k(t):
    return eat(t, None, ("어제 %d등 · Yesterday's #%d" % (rk(KY, PRANK), rk(KY, PRANK)), '%d칸을 따먹혔어!' % lostby(KY)), ('순위 · Rank', '%d등에서 %d등' % (rk(KY, PRANK), rk(KY))), LEAD + TM['c5'], 170, PLAND[KY], KY, [], ('@%s 은 15일 연속 참가가 끊겼어' % NAME[JG], '@%s ended a 15-day streak' % NAME[JG]))

def s3a(t):
    bx = [(took(AR, SP), '@%s 땅 %d칸' % (NAME[SP], len(took(AR, SP))), -1)]
    return eat(t, AR, ('상승 · Climber', '%d칸을 따먹었어!' % gain(AR)), ('순위 · Rank', '%d등에서 %d등!' % (rk(AR, PRANK), rk(AR))), LEAD + TM['c6'], 170, LAND[AR], AR, bx, ('겹치면 작은 땅이 따먹어', 'When lands overlap, the smaller one takes it'))

def s4(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    jheader(d, '%d일차 · Day %d' % (DAY + 1, DAY + 1), '오늘 방향은 %s!' % DKO, 0.0, t)
    draw_map(img, WV, {p: mix(c, EMPTY, 0.35) for p, c in CELLS.items()})
    k = prog(t, 0.2, 0.6)
    if k > 0:
        slide = 46 * math.sin(max(0, t - 0.6) * 5.0)
        cx, cy = W / 2 + DX * slide, MAP_Y + MAP_S / 2 + DY * slide
        L = (520 if DX else 440) * pop(k)
        big_arrow(d, cx + 10, cy + 12, DX, DY, L, (200, 208, 200))
        big_arrow(d, cx, cy, DX, DY, L, ACCENT)
    pill(d, W / 2, BELOW + 45, 'Today: %s' % DEN.upper(), INK, J(64), prog(t, 0.5, 0.8))
    T2 = LEAD + TM['dc']
    pill(d, W / 2, MAP_Y + 100, '이번에는 운영자가 정했어!', INK, F('Black', 46), prog(t, T2, T2 + 0.35))
    return img

def s5(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['ob']
    jheader(d, '땅 주인은 · Landowners', '숫자 하나, 1~10!', 0.0, t)
    draw_map(img, WV, {p: mix(c, EMPTY, 0.55) for p, c in CELLS.items()}, vault_pulse=(t * 0.9) % 1.0, cave_pulse=(t * 0.9 + 0.5) % 1.0)
    k1 = prog(t, 0.2, 0.55)
    pill(d, W / 2, MAP_Y + 190, '땅이 있으면  1~10', INK, J(84), k1)
    pill(d, W / 2, MAP_Y + 300, '적은 만큼 %s%s 넓어져  ·  Grow %s by that many' % (DKO, '로' if DKO in ('위', '아래') else '으로', DEN), PANEL, F('Bold', 33), k1, fg=INK)
    k3 = prog(t, T2, T2 + 0.35)
    pill(d, W / 2, MAP_Y + 520, '팔로우해야 땅이 유지돼!', ACCENT, J(76 * (1 + 0.03 * math.sin(t * 8))), k3)
    pill(d, W / 2, MAP_Y + 620, 'Follow @ddang.game to keep your land', PANEL, F('Bold', 34), k3, fg=INK)
    lk = ease_out(prog(t, 0.6, 0.95))
    text_c(d, (W / 2, BELOW + 20), '마감: 내일 저녁 6시  ·  Closes 6 PM KST tomorrow', F('Bold', 38), mix(PAPER, INK, lk))
    text_c(d, (W / 2, BELOW + 82), '지도 보기 → 프로필 링크  ·  Map: link in bio', F('Bold', 34), mix(PAPER, MUTED, lk))
    return img

SC = [s0, s1, s2, s3, s3t, s3k, s3a, s4, s5]
def frame(i, t):
    img = SC[i](t); draw_cap(img, CAPS[i], NLEN[i], LEAD, t); return img

if __name__ == '__main__':
    if sys.argv[1] == 'info':
        print(json.dumps({'dur': DUR, 'lead': LEAD, 'nlen': NLEN, 'total': sum(DUR), 'top': TOP, 'tx': len(LAND[TX]), 'ky': [lostby(KY), rk(KY, PRANK), rk(KY)], 'ar': [gain(AR), rk(AR, PRANK), rk(AR), len(took(AR, SP))], 'owners': len(LAND), 'bae': len(LAND[BAE])}, ensure_ascii=False))
    elif sys.argv[1] == 'preview':
        picks = [(1, NLEN[1]), (2, NLEN[2]), (3, 1.6), (3, NLEN[3]), (4, NLEN[4]), (5, NLEN[5]), (6, NLEN[6]), (7, NLEN[7])]
        sheet = Image.new('RGB', (270 * 4, 480 * 2), 'white')
        for j, (i, t) in enumerate(picks): sheet.paste(frame(i, t).resize((270, 480)), ((j % 4) * 270, (j // 4) * 480))
        sheet.save(P('prev.jpg'), quality=80); print('ok')
    else:
        i = int(sys.argv[2]) - 1
        render_scene(lambda t: frame(i, t), DUR[i], P('v_%d.mp4' % (i + 1)))
