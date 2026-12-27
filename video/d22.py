# -*- coding: utf-8 -*-
"""22일차 영상(21일차 결과). python3 d22.py info | preview | scene N"""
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
NEWS = [ID[n] for n in ('1esxnoo', 'choijihwan16', 'gayul886fgs', 'pastel_kanna')]
MLAND = LAND; MCELLS = CELLS
JG = ID['jangeunu33']
HIT = sorted([o for o in LAND if o != HA and took(o, HA)], key=lambda o: -len(took(o, HA)))
HLOST = sum(len(took(o, HA)) for o in HIT)
CLUB = [o for o in RANK if len(LAND[o]) >= 1000]
NEWCLUB = [o for o in CLUB if len(PLAND.get(o, [])) < 1000]
DECIDER = TM.get('decider')
DIRS = {'U': ('위', '위쪽', 'up', 0, -1), 'D': ('아래', '아래쪽', 'down', 0, 1), 'L': ('왼쪽', '왼쪽', 'left', -1, 0), 'R': ('오른쪽', '오른쪽', 'right', 1, 0)}
DIRK = TM['dir']
DJ = '로' if PDIR in 'UD' else '으로'
DKO, DKO2, DEN, DX, DY = DIRS[DIRK]
DJ = '로' if PDIR in 'UD' else '으로'
def gained(o): return len(LAND[o]) - len(PLAND[o])
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 %d까지, 숫자 하나만 써줘!" % S, "New here? Just comment one number, 1 to %d!" % S, TM['s0b'])],
    [("%d일차 결과! 다들 %s%s 넓혔어." % (DAY, DIRS[PDIR][0], DJ), "Day %d results: everyone pushed %s." % (DAY, DIRS[PDIR][2]), 0), ("1등은 하루 동안 딱 %d칸 늘었어!" % gained(HA), "First place grew just %d square all day!" % gained(HA), TM['s1b'])],
    [("새 참가자가 네 명이나 들어왔어!", "Four new players joined!", 0), ("땅 주인은 이제 %d명이야." % len(LAND), "That makes %d landowners." % len(LAND), TM['c1'])],
    [("이 땅은 하루에 %d칸을 넓혀서," % gained(BB), "This land grew %d squares in one day" % gained(BB), 0), ("%d등에서 %d등이 됐어!" % (rk(BB, PRANK), rk(BB)), "and jumped from #%d to #%d!" % (rk(BB, PRANK), rk(BB)), TM['c2'])],
    [("1등 땅은 두 사람한테 %d칸을 따먹혔어." % HLOST, "Two players took %d squares from #1." % HLOST, 0)],
    [("어제 %d등이던 땅은," % rk(SP, PRANK), "Yesterday's #%d" % rk(SP, PRANK), 0), ("%d칸을 따먹혀서 %d등이 됐어." % (len(took(AR, SP)), rk(SP)), "lost %d squares and fell to #%d." % (len(took(AR, SP)), rk(SP)), TM['c4'])],
    [("이 땅은 %d칸을 따먹고," % len(took(SI, AR)), "This land took %d squares" % len(took(SI, AR)), 0), ("%d등에서 %d등이 됐어!" % (rk(SI, PRANK), rk(SI)), "and climbed from #%d to #%d!" % (rk(SI, PRANK), rk(SI)), TM['c5'])],
    [("이 두 땅은 숫자를 적었는데 한 칸도 못 넓혔어.", "These two commented a number but couldn't grow at all.", 0), ("자기보다 작은 땅은 따먹을 수 없거든.", "You can't take squares from a smaller land.", TM['c6'])],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0), ("이번에는 새로 온 참가자가 정했어!", "Picked by a new player, @%s!" % DECIDER, TM['dc'])],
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
    else: jheader(d, '지금 1등 · First place', '하루에 딱 %d칸, %s칸' % (gained(HA), format(TOP, ',')), T2, t)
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
    if t < T2: jheader(d, '새 참가자 · New players', '네 명이 들어왔어!', 0.0, t)
    else: jheader(d, '땅 주인 · Landowners', '이제 %d명!' % len(LAND), T2, t)
    v = lerp_view(WV, WIDE, ease(prog(t, 0.1, 0.9)))
    draw_map(img, v, {p: mix(c, EMPTY, 0.45) for p, c in CELLS.items()}, show_special=False)
    for j, o in enumerate(NEWS):
        c = LAND[o][0]; kk = prog(t, 0.9 + 0.3 * j, 1.2 + 0.3 * j)
        if kk <= 0: continue
        cx, cy = v.px(c[0] + 0.5, c[1] + 0.5); r = 28 + 9 * math.sin(t * 7 + j)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ACCENT, width=8)
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=color_of(o), outline=INK, width=3)
        ty = cy + {'1esxnoo': 66, 'choijihwan16': -66, 'gayul886fgs': 66, 'pastel_kanna': -132}.get(NAME[o], 66)
        tag(d, clamp(cx - 150, MAP_X + 20, MAP_X + MAP_S - 340), clamp(ty, MAP_Y + 60, MAP_Y + MAP_S - 40), '@%s' % NAME[o], kk, 1, F('Bold', 34), fill=ACCENT)
    below(d, t, 0.6, '숫자 하나면 누구나 들어와', 'Anyone can join with one number, 1 to %d' % S)
    return img

def s3(t):
    bx = [(took(BB, HA), '1등 @%s 땅 %d칸' % (NAME[HA], len(took(BB, HA))), -1)]
    return eat(t, BB, ('오늘의 최다 · Biggest gain', '하루에 +%d칸!' % gained(BB)), ('순위 · Rank', '%d등에서 %d등!' % (rk(BB, PRANK), rk(BB))), LEAD + TM['c2'], 170, LAND[BB], BB, bx, ('2,000칸까지 %d칸 남았어' % (2000 - len(LAND[BB])), '%d squares to go to 2,000' % (2000 - len(LAND[BB]))))

def s3a(t):
    bx = [(took(o, HA), '@%s  +%d' % (NAME[o], len(took(o, HA))), -1 if j % 2 == 0 else 1) for j, o in enumerate(HIT[:2])]
    return eat(t, None, ('1등 협공 · Everyone vs #1', '두 사람이 1등 땅을!'), ('1등 협공 · Everyone vs #1', '두 사람이 1등 땅을!'), 99, 170, PLAND[HA], HA, bx, ('그래서 1등은 하루에 딱 %d칸' % gained(HA), 'So #1 grew just %d square today' % gained(HA)))

def s3b(t):
    bx = [(took(AR, SP), '@%s  +%d' % (NAME[AR], len(took(AR, SP))), -1)]
    return eat(t, AR, ("어제 %d등 · Yesterday's #%d" % (rk(SP, PRANK), rk(SP, PRANK)), '%d칸을 따먹혔어!' % len(took(AR, SP))), ('순위 · Rank', '%d등에서 %d등!' % (rk(SP, PRANK), rk(SP))), LEAD + TM['c4'], 150, PLAND[SP], SP, bx, ('숫자를 안 적은 날 따먹혔어', 'It lost them on a day it skipped'))

def s3s(t):
    bx = [(took(SI, AR), '@%s 땅 %d칸' % (NAME[AR], len(took(SI, AR))), -1)]
    return eat(t, SI, ('상승 · Climber', '%d칸을 따먹었어!' % len(took(SI, AR))), ('순위 · Rank', '%d등에서 %d등!' % (rk(SI, PRANK), rk(SI))), LEAD + TM['c5'], 150, LAND[SI], SI, bx, ('겹치면 작은 땅이 따먹어', 'When lands overlap, the smaller one takes it'))

def s3c(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['c6']
    if t < T2: jheader(d, '막힌 땅 · Blocked', '숫자를 적어도 0칸!', 0.0, t)
    else: jheader(d, '규칙 · Rule', '작은 땅은 못 따먹어', T2, t)
    v = lerp_view(WV, zoom_to(LAND[JG] + LAND[KIM], 170), ease(prog(t, 0.05, 0.8)))
    cells = {p: mix(c, EMPTY, 0.6) for p, c in CELLS.items()}
    for o in (JG, KIM):
        for c in LAND[o]: cells[c] = color_of(o)
    draw_map(img, v, cells, show_special=False)
    for j, o in enumerate((JG, KIM)):
        x0, y0, x1, y1 = box(LAND[o]); cx, cy = v.px((x0 + x1) / 2, y0 if j == 0 else y1)
        tag(d, clamp(cx - 260, MAP_X + 20, MAP_X + MAP_S - 520), clamp(cy + (-50 if j == 0 else 50), MAP_Y + 60, MAP_Y + MAP_S - 40), '@%s  %s칸 그대로' % (NAME[o], format(len(LAND[o]), ',')), prog(t, 0.5 + 0.3 * j, 0.8 + 0.3 * j), 1, F('Bold', 36))
    below(d, t, 1.0, '오른쪽이 전부 더 작은 땅이었어', 'Everything to their right was a smaller land')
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
    pill(d, W / 2, MAP_Y + 100, '신입 @%s 가 정했어!' % DECIDER, INK, F('Black', 46), prog(t, T2, T2 + 0.35))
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
        print(json.dumps({'dur': DUR, 'nlen': NLEN, 'total': sum(DUR), 'lead': LEAD, 'top': TOP, 'ha': gained(HA), 'bb': [gained(BB), rk(BB, PRANK), rk(BB), len(took(BB, HA))], 'hit': [(NAME[o], len(took(o, HA))) for o in HIT], 'hlost': HLOST, 'sp': [rk(SP, PRANK), rk(SP), len(took(AR, SP))], 'si': [rk(SI, PRANK), rk(SI), len(took(SI, AR))], 'owners': len(LAND), 'win': [WV.span, WIDE.span]}))
    elif sys.argv[1] == 'preview':
        picks = [(1, NLEN[1]), (2, NLEN[2]), (3, NLEN[3]), (4, NLEN[4]), (5, NLEN[5]), (6, NLEN[6]), (7, NLEN[7]), (8, NLEN[8])]
        sheet = Image.new('RGB', (270 * 4, 480 * 2), 'white')
        for j, (i, t) in enumerate(picks): sheet.paste(frame(i, t).resize((270, 480)), ((j % 4) * 270, (j // 4) * 480))
        sheet.save(P('prev.jpg'), quality=80); print('ok')
    else:
        i = int(sys.argv[2]) - 1
        render_scene(lambda t: frame(i, t), DUR[i], P('v_%d.mp4' % (i + 1)))
