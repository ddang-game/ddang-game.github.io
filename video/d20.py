# -*- coding: utf-8 -*-
"""20일차 영상(19일차 결과 + 뒤늦은 ? 칸 발동). python3 d20.py info | preview | scene N"""
import sys, os, json, math
sys.path.insert(0, os.path.expanduser('~/land/kit'))
from kit import *
import kit
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
TM = json.load(open(P('times.json')))
NS = 10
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
WV = window({o: cs for o, cs in LAND.items() if len(cs) > 1})
WIDE = window(LAND)
FULL = View(0, 0, S)
OFF = st.get('expanded', {}).get('offset', 200); OLD = st.get('expanded', {}).get('from', 100)
def took(w, l=None): return [c for c in LAND[w] if pg[c[1] * S + c[0]] not in (None, w) and (l is None or pg[c[1] * S + c[0]] == l)]
HA = RANK[0]
KY, CH, SI, BB, TX, AR, SE, ZZ, KIM = [ID[n] for n in ('kyungvely_96', '99_ch4n', 'si_wox3', 'bb_bobbobdilala', 'txe_jexng._.12', '2diet_ari2', 'seulmin7303', 'zzi._.eunee', 'kim_ji.hwan')]
PRANK = sorted(PLAND, key=lambda o: (-len(PLAND[o]), o))
def rk(o, R=None): return (R or RANK).index(o) + 1
def gain(o): return sum(len(took(o, l)) for l in PLAND if l != o)
SP = ID['sppppio']; NEWP = ID['bae_da_heen_0122']
_mid = json.load(open(P('mid.json')))
mg, MLAND = decode_grid(_mid['history'][-1]['grid'], S)
MCELLS = {c: color_of(o) for o, cs in MLAND.items() for c in cs}
MRANK = sorted(MLAND, key=lambda o: (-len(MLAND[o]), o))
LOST = sorted(set(MLAND[TX]) - set(LAND[TX]))
BLAND = dict(MLAND); BLAND[TX] = LAND[TX]
BCELLS = {c: color_of(o) for o, cs in BLAND.items() for c in cs}
EXTRA = sorted(set(LAND[AR]) - set(MLAND[AR]))
Q_TX, Q_ZZ, Q_AR = (276, 226), (244, 263), (291, 255)
CLUB = [o for o in RANK if len(LAND[o]) >= 1000]
NEWCLUB = [o for o in CLUB if len(PLAND.get(o, [])) < 1000]
DECIDER = TM.get('decider')
DIRS = {'U': ('위', '위쪽', 'up', 0, -1), 'D': ('아래', '아래쪽', 'down', 0, 1), 'L': ('왼쪽', '왼쪽', 'left', -1, 0), 'R': ('오른쪽', '오른쪽', 'right', 1, 0)}
DIRK = TM['dir']
DJ = '로' if PDIR in 'UD' else '으로'
DKO, DKO2, DEN, DX, DY = DIRS[DIRK]
DJ = '로' if PDIR in 'UD' else '으로'
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 %d까지, 숫자 하나만 써줘!" % S, "New here? Just comment one number, 1 to %d!" % S, TM['s0b'])],
    [("%d일차 결과! 다들 %s%s 쭉 넓혔어." % (DAY, DIRS[PDIR][0], DJ), "Day %d results: everyone pushed %s." % (DAY, DIRS[PDIR][2]), 0), ("1등은 %s칸!" % format(TOP, ','), "First place: %s squares!" % format(TOP, ','), TM['s1b'])],
    [("새 참가자도 들어왔어!", "A new player joined!", 0), ("444번 줄에 첫 땅이 생겼어.", "Their first land is in column 444.", TM['c1'])],
    [("이 땅은 2등까지 올라갔는데,", "This land climbed to #2, but", 0), ("전에 밟았던 ? 칸이 뒤늦게 터졌어.", "a ? square it stepped on earlier went off late.", TM['c2a']), ("폭탄이야! 땅이 절반으로 줄었어.", "A bomb! Half the land is gone.", TM['c2'])],
    [("이 땅이 밟은 ? 칸은 지름길이었어!", "This land's ? square was a shortcut!", 0), ("한 번 더 넓혀서, %d등에서 %d등이 됐어." % (rk(AR, PRANK), rk(AR)), "It grew again and jumped from #%d to #%d." % (rk(AR, PRANK), rk(AR)), TM['c3'])],
    [("이 땅이 전에 밟았던 ? 칸은 감옥이었어.", "This land's earlier ? square was a jail.", 0), ("오늘 하루는 쉬어야 해.", "It sits out today.", TM['c4'])],
    [("전에 1등이던 이 땅은,", "This former #1", 0), ("두 사람 땅을 따먹고 %d등으로 올라왔어!" % rk(SI), "took squares from two players and climbed to #%d!" % rk(SI), TM['c5'])],
    [("1,000칸을 넘긴 사람은 이제 %d명이야!" % len(CLUB), "%d players are now past 1,000 squares!" % len(CLUB), 0)],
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
    else: jheader(d, '지금 1등 · First place', '%s칸!' % format(TOP, ','), T2, t)
    draw_map(img, WV, grown(ease(prog(t, 0.5, 2.0)), L_=MLAND))
    kk = prog(t, 1.7, 2.0)
    if kk > 0 and t < T2:
        for o in MLAND:
            if o not in PLAND: continue
            n = len(MLAND[o]) - len(PLAND[o])
            if abs(n) < 100: continue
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
    if t < T2: jheader(d, '새 참가자 · New player', '새 땅이 생겼어!', 0.0, t)
    else: jheader(d, '첫 땅 · First land', '444번 줄!', T2, t)
    v = lerp_view(WV, WIDE, ease(prog(t, 0.1, 0.9)))
    draw_map(img, v, {p: mix(c, EMPTY, 0.45) for p, c in MCELLS.items()}, show_special=False)
    c = LAND[NEWP][0]; kk = prog(t, 0.9, 1.2)
    if kk > 0:
        cx, cy = v.px(c[0] + 0.5, c[1] + 0.5); r = 34 + 12 * math.sin(t * 7)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ACCENT, width=8)
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=color_of(NEWP), outline=INK, width=3)
        tag(d, clamp(cx - 430, MAP_X + 20, MAP_X + MAP_S - 470), cy - 80, '@%s' % NAME[NEWP], kk, 1, F('Bold', 38), fill=ACCENT)
    below(d, t, 0.6, '숫자 하나면 누구나 들어와', 'Anyone can join with one number, 1 to %d' % S)
    return img

def s3(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    TA = LEAD + TM['c2a']; T2 = LEAD + TM['c2']
    if t < TA: jheader(d, '2등까지 · Up to #2', '%s칸까지 올라갔는데' % format(len(MLAND[TX]), ','), 0.0, t)
    elif t < T2: jheader(d, '%d일차에 밟은 ? 칸 · A ? square from Day 16' % 16, '뒤늦게 터졌어!', TA, t)
    else: jheader(d, '폭탄 · Bomb', '땅이 절반으로!', T2, t)
    v = lerp_view(WV, zoom_to(MLAND[TX], 130), ease(prog(t, 0.05, 0.8)))
    cells = dict(MCELLS)
    if t >= T2:
        k = prog(t, T2, T2 + 0.7)
        for c in LOST: cells[c] = mix(PANEL, EMPTY, k) if k < 1 else EMPTY
        if k < 1:
            for c in LOST: cells[c] = mix(ACCENT, cells[c], clamp(k * 1.6))
    draw_map(img, v, cells, show_special=False)
    if t >= TA: ring(d, v, Q_TX, t, ACCENT if t >= T2 else INK)
    x0, y0, x1, y1 = box(LAND[TX]); cx, cy = v.px(x0, y1)
    cx = clamp(cx + 20, MAP_X + 20, MAP_X + MAP_S - 560); cy = clamp(cy - 60, MAP_Y + 60, MAP_Y + MAP_S - 40)
    if t < T2: tag(d, cx, cy, '@%s  2등 %s칸' % (NAME[TX], format(len(MLAND[TX]), ',')), prog(t, 0.5, 0.8), 1, F('Bold', 36))
    else: tag(d, cx, cy, '@%s  %s칸 → %s칸, %d등' % (NAME[TX], format(len(MLAND[TX]), ','), format(len(LAND[TX]), ','), rk(TX)), 1, 1, F('Bold', 36), fill=ACCENT)
    below(d, t, 1.0, '폭탄을 밟으면 땅이 절반으로', 'Step on a bomb and lose half your land')
    return img

def s3a(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['c3']
    if t < T2: jheader(d, '? 칸 · ? square', '지름길이었어!', 0.0, t)
    else: jheader(d, '순위 · Rank', '%d등에서 %d등!' % (rk(AR, PRANK), rk(AR)), T2, t)
    v = lerp_view(WV, zoom_to(LAND[AR], 130), ease(prog(t, 0.05, 0.8)))
    k = ease(prog(t, 1.2, 2.4))
    cells = grown(k, only=AR, P_=BLAND, L_=LAND, PC=BCELLS, dirn='D')
    if k >= 1:
        pr = 0.5 + 0.5 * math.sin(t * 9)
        for c in EXTRA: cells[c] = mix(color_of(AR), PANEL, 0.3 * pr)
    draw_map(img, v, cells, show_special=False)
    if t < 2.4: ring(d, v, Q_AR, t)
    x0, y0, x1, y1 = box(MLAND[AR]); cx, cy = v.px(x0, y0)
    tag(d, clamp(cx + 20, MAP_X + 20, MAP_X + MAP_S - 520), clamp(cy + 60, MAP_Y + 60, MAP_Y + MAP_S - 40), '@%s  %s칸 → %s칸' % (NAME[AR], format(len(PLAND[AR]), ','), format(len(LAND[AR]), ',')), prog(t, 0.5, 0.8), 1, F('Bold', 36))
    kk = prog(t, 2.4, 2.7)
    if kk > 0:
        qx0, qy0, qx1, qy1 = box(EXTRA); qa = v.px(qx0, qy0); qb = v.px(qx1, qy1)
        d.rounded_rectangle((qa[0] - 5, qa[1] - 5, qb[0] + 5, qb[1] + 5), 8, outline=INK, width=5)
        tag(d, clamp(qa[0] + 10, MAP_X + 20, MAP_X + MAP_S - 460), clamp(qb[1] + 44, MAP_Y + 50, MAP_Y + MAP_S - 40), '지름길로 한 번 더  +%d칸' % len(EXTRA), kk, 1, F('Bold', 34), fill=ACCENT)
    below(d, t, 1.0, '지름길을 밟으면 한 번 더 넓어져', 'Step on a shortcut and grow twice')
    return img

def s3b(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['c4']
    if t < T2: jheader(d, '16일차에 밟은 ? 칸 · A ? square from Day 16', '감옥이었어!', 0.0, t)
    else: jheader(d, '감옥 · Jail', '오늘 하루 쉬어!', T2, t)
    v = lerp_view(WV, zoom_to(LAND[ZZ], 130), ease(prog(t, 0.05, 0.8)))
    cells = dict(CELLS); pr = 0.5 + 0.5 * math.sin(t * 6)
    if t > 0.9:
        for c in LAND[ZZ]: cells[c] = mix(color_of(ZZ), INK, 0.25 + 0.2 * pr)
    draw_map(img, v, cells, show_special=False)
    ring(d, v, Q_ZZ, t, PANEL)
    x0, y0, x1, y1 = box(LAND[ZZ]); cx, cy = v.px((x0 + x1) / 2, (y0 + y1) / 2)
    pill(d, clamp(cx, MAP_X + 330, MAP_X + MAP_S - 330), clamp(cy, MAP_Y + 120, MAP_Y + MAP_S - 120), '@%s 오늘은 쉬는 날' % NAME[ZZ], INK, F('Black', 40), prog(t, T2, T2 + 0.35))
    below(d, t, 1.0, '쉬는 동안 땅은 보호가 없어', 'No protection for the land while in jail')
    return img

def s3s(t):
    bx = [(took(SI, SP), '@%s 땅 %d칸' % (NAME[SP], len(took(SI, SP))), -1)]
    return eat(t, SI, ('전 1등의 복귀 · Former #1 is back', '두 사람 땅을 따먹었어!'), ('순위 · Rank', '%d등에서 %d등!' % (rk(SI, PRANK), rk(SI))), LEAD + TM['c5'], 140, LAND[SI], SI, bx, ('@%s 땅도 %d칸 따먹었어' % (NAME[CH], len(took(SI, CH))), 'Plus %d squares from @%s' % (len(took(SI, CH)), NAME[CH])))

def s3c(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    jheader(d, '1,000칸 클럽 · 1,000 Club', '이제 %d명!' % len(CLUB), 0.0, t)
    cells = {p: mix(c, EMPTY, 0.55) for p, c in CELLS.items()}
    for o in CLUB:
        for c in LAND[o]: cells[c] = color_of(o)
    draw_map(img, WV, cells, show_special=False)
    for j, o in enumerate(CLUB):
        kk = prog(t, 0.15 + 0.16 * j, 0.4 + 0.16 * j)
        new = o in NEWCLUB
        pill(d, W / 2, MAP_Y + 70 + 80 * j, '%d등 @%s  %s칸%s' % (j + 1, NAME[o], format(len(LAND[o]), ','), '  NEW' if new else ''), ACCENT if new else INK, F('Black', 34), kk)
    below(d, t, 0.5, '오늘 넘은 사람 %d명' % len(NEWCLUB), '%d players crossed 1,000 today' % len(NEWCLUB))
    return img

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

SC = [s0, s1, s2, s3, s3a, s3b, s3s, s3c, s4, s5]
def frame(i, t):
    img = SC[i](t); draw_cap(img, CAPS[i], NLEN[i], LEAD, t); return img

if __name__ == '__main__':
    if sys.argv[1] == 'info':
        print(json.dumps({'dur': DUR, 'nlen': NLEN, 'total': sum(DUR), 'lead': LEAD, 'top': TOP, 'lost': len(LOST), 'extra': len(EXTRA), 'tx': [len(MLAND[TX]), len(LAND[TX]), MRANK.index(TX) + 1, rk(TX)], 'ar': [rk(AR, PRANK), MRANK.index(AR) + 1, rk(AR)], 'si': [rk(SI, PRANK), rk(SI), len(took(SI, SP)), len(took(SI, CH))], 'club': [NAME[o] for o in CLUB], 'new': [NAME[o] for o in NEWCLUB], 'win': [WV.span, WIDE.span]}))
    elif sys.argv[1] == 'preview':
        picks = [(1, NLEN[1]), (2, NLEN[2]), (3, TM['c2a'] + 0.9), (3, NLEN[3]), (4, NLEN[4]), (5, NLEN[5]), (6, NLEN[6]), (7, NLEN[7])]
        sheet = Image.new('RGB', (270 * 4, 480 * 2), 'white')
        for j, (i, t) in enumerate(picks): sheet.paste(frame(i, t).resize((270, 480)), ((j % 4) * 270, (j // 4) * 480))
        sheet.save(P('prev.jpg'), quality=80); print('ok')
    else:
        i = int(sys.argv[2]) - 1
        render_scene(lambda t: frame(i, t), DUR[i], P('v_%d.mp4' % (i + 1)))
