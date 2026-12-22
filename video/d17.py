# -*- coding: utf-8 -*-
"""17일차 영상(16일차 결과). python3 d17.py info | preview | scene N"""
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
WV = window(LAND)
FULL = View(0, 0, S)
OFF = st.get('expanded', {}).get('offset', 200); OLD = st.get('expanded', {}).get('from', 100)
def took(w, l=None): return [c for c in LAND[w] if pg[c[1] * S + c[0]] not in (None, w) and (l is None or pg[c[1] * S + c[0]] == l)]
HA = RANK[0]
KY, CH, SI, BB, TX, AR, SP, JJ = [ID[n] for n in ('kyungvely_96', '99_ch4n', 'si_wox3', 'bb_bobbobdilala', 'txe_jexng._.12', '2diet_ari2', 'sppppio', 'jj.gxxn_love')]
PRANK = sorted(PLAND, key=lambda o: (-len(PLAND[o]), o))
def rk(o, R=None): return (R or RANK).index(o) + 1
_left = {}
for c in PLAND[AR]: _left[c[1]] = min(_left.get(c[1], 999), c[0])
_adv = set(c for c in GROW[AR] if c[1] in _left and _left[c[1]] - 10 <= c[0] < _left[c[1]])
PIECE = [c for c in took(AR, SP) if c not in _adv]
OUT = [o for o in PLAND if o not in LAND]
DECIDER = TM.get('decider')
DIRS = {'U': ('위', '위쪽', 'up', 0, -1), 'D': ('아래', '아래쪽', 'down', 0, 1), 'L': ('왼쪽', '왼쪽', 'left', -1, 0), 'R': ('오른쪽', '오른쪽', 'right', 1, 0)}
DIRK = TM['dir']
DJ = '로' if PDIR in 'UD' else '으로'
DKO, DKO2, DEN, DX, DY = DIRS[DIRK]
DJ = '로' if PDIR in 'UD' else '으로'
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 %d까지, 숫자 하나만 써줘!" % S, "New here? Just comment one number, 1 to %d!" % S, TM['s0b'])],
    [("%d일차 결과! 다들 %s%s 쭉 넓혔어." % (DAY, DIRS[PDIR][0], DJ), "Day %d results: everyone pushed %s." % (DAY, DIRS[PDIR][2]), 0), ("1등은 처음으로 2,000칸을 넘었어!", "First place just passed 2,000 squares!", TM['s1b'])],
    [("이 땅은 하루에 %d칸이나 넓혔어!" % (len(LAND[KY]) - len(PLAND[KY])), "This land grew %d squares in one day!" % (len(LAND[KY]) - len(PLAND[KY])), 0), ("세 사람 땅을 따먹었거든.", "It took squares from three players.", TM['c2'])],
    [("이 땅은 1등 땅까지 따먹고,", "This one even took squares from #1", 0), ("%d등을 되찾았어!" % rk(CH), "and took back #%d!" % rk(CH), TM['c3'])],
    [("어제 %d등이던 땅은," % rk(TX, PRANK), "Yesterday's #%d" % rk(TX, PRANK), 0), ("%d칸을 따먹혀서 %d등이 됐어." % (len(took(BB, TX)), rk(TX)), "lost %d squares and fell to #%d." % (len(took(BB, TX)), rk(TX)), TM['c4'])],
    [("갈라졌던 이 땅은, 이번에는 남의 땅을 갈랐어.", "Cut in two last time, this land did the cutting.", 0), ("작은 땅 하나는 통째로 따먹었어!", "It also swallowed a small land whole!", TM['c5'])],
    [("땅을 다 따먹힌 사람은 %d명." % len(OUT), "%d players lost all their land." % len(OUT), 0), ("숫자 하나만 쓰면 다시 들어올 수 있어!", "Comment one number to come back in!", TM['c6'])],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0)],
    [("땅이 있는 사람은 1부터 10까지!", "Have land? Comment 1 to 10!", 0), ("그리고 팔로우해야 땅이 유지돼!", "And follow us to keep your land!", TM['ob'])],
]

def grown(k, only=None):
    cells = dict(PCELLS)
    AX = 0 if PDIR in 'LR' else 1
    for o, cs in GROW.items():
        if only is not None and o != only: continue
        col = color_of(o); ys = sorted(set(c[AX] for c in cs), reverse=PDIR in 'LU')
        full = len(ys) * k; n = int(full + 1e-6); fr = full - n
        for c in cs:
            j = ys.index(c[AX])
            if j < n: cells[c] = col
            elif j == n and fr > 0: cells[c] = mix(cells.get(c, EMPTY), col, fr)
    return cells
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
    else: jheader(d, '지금 1등 · First place', '처음으로 2,000칸 돌파!', T2, t)
    draw_map(img, WV, grown(ease(prog(t, 0.5, 2.0))))
    kk = prog(t, 1.7, 2.0)
    if kk > 0 and t < T2:
        for o in LAND:
            if o not in PLAND: continue
            n = len(LAND[o]) - len(PLAND[o])
            if abs(n) < 100: continue
            cs = LAND[o]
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
            for c in cs: cells[c] = mix(color_of(who), PANEL, 0.3 * pr)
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
    bx = [(took(KY, o), '@%s 땅 %d칸' % (NAME[o], len(took(KY, o))), -1 if j % 2 == 0 else 1) for j, o in enumerate(sorted([o for o in PLAND if o != KY and took(KY, o)], key=lambda o: -len(took(KY, o))))]
    return eat(t, KY, ('오늘의 최다 · Biggest gain', '하루에 +%d칸!' % (len(LAND[KY]) - len(PLAND[KY]))), ('정복자 · Conqueror', '세 사람 땅을 따먹었어!'), LEAD + TM['c2'], 90, LAND[KY], KY, bx, ('겹치면 작은 땅이 따먹어', 'When lands overlap, the smaller one takes it'))

def s3(t):
    bx = [(took(CH, HA), '1등 @%s 땅 %d칸' % (NAME[HA], len(took(CH, HA))), -1), (took(CH, SI), '@%s 땅 %d칸' % (NAME[SI], len(took(CH, SI))), 1)]
    return eat(t, CH, ('되갚기 · Payback', '1등 땅까지 따먹었어!'), ('순위 · Rank', '%d등에서 %d등!' % (rk(CH, PRANK), rk(CH))), LEAD + TM['c3'], 120, LAND[CH], CH, bx, ('1등 땅도 작은 땅한테는 따먹혀', 'Even #1 loses squares to a smaller land'))

def s3a(t):
    bx = [(took(BB, TX), '@%s  +%d' % (NAME[BB], len(took(BB, TX))), 1)]
    return eat(t, BB, ("어제 %d등 · Yesterday's #%d" % (rk(TX, PRANK), rk(TX, PRANK)), '%d칸을 따먹혔어!' % len(took(BB, TX))), ('순위 · Rank', '%d등에서 %d등!' % (rk(TX, PRANK), rk(TX))), LEAD + TM['c4'], 120, PLAND[TX], TX, bx, ('큰 땅일수록 더 많이 따먹혀', 'The bigger the land, the more it can lose'))

def s3b(t):
    jj = [c for c in LAND[AR] if pg[c[1] * S + c[0]] == JJ]
    bx = [(took(AR, SP), '@%s 땅을 갈라 %d칸' % (NAME[SP], len(took(AR, SP))), -1), (jj, '@%s 땅 %d칸 통째로' % (NAME[JJ], len(jj)), 1)]
    return eat(t, AR, ('반격 · Payback time', '이번에는 남의 땅을 갈랐어!'), ('싹쓸이 · Clean sweep', '작은 땅은 통째로!'), LEAD + TM['c5'], 90, LAND[AR] + jj, AR, bx, ('갈라지면 큰 쪽만 남아', 'When land is split, only the bigger part stays'))

def s3c(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['c6']
    if t < T2: jheader(d, '0칸 · No land left', '땅을 다 따먹힌 %d명' % len(OUT), 0.0, t)
    else: jheader(d, '다시 입주 · Come back', '숫자 하나면 돼!', T2, t)
    draw_map(img, WV, {p: mix(c, EMPTY, 0.55) for p, c in CELLS.items()}, show_special=False)
    for j, o in enumerate(OUT):
        kk = prog(t, 0.4 + 0.35 * j, 0.7 + 0.35 * j)
        pill(d, W / 2, MAP_Y + 150 + 130 * j, '@%s  0칸' % NAME[o], INK, F('Black', 46), kk)
    k3 = prog(t, T2, T2 + 0.35)
    pill(d, W / 2, MAP_Y + 620, '숫자 하나 쓰면 다시 입주!', ACCENT, J(76 * (1 + 0.03 * math.sin(t * 8))), k3)
    pill(d, W / 2, MAP_Y + 720, 'Comment one number, 1 to %d, to come back' % S, PANEL, F('Bold', 34), k3, fg=INK)
    below(d, t, 0.6, '땅이 없으면 1부터 %d까지' % S, 'No land? Comment one number, 1 to %d' % S)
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

SC = [s0, s1, s2, s3, s3a, s3b, s3c, s4, s5]
def frame(i, t):
    img = SC[i](t); draw_cap(img, CAPS[i], NLEN[i], LEAD, t); return img

if __name__ == '__main__':
    if sys.argv[1] == 'info':
        print(json.dumps({'dur': DUR, 'nlen': NLEN, 'total': sum(DUR), 'lead': LEAD, 'top': TOP, 'piece': len(PIECE), 'out': [NAME[o] for o in OUT], 'ky': [(NAME[o], len(took(KY, o))) for o in PLAND if o != KY and took(KY, o)], 'ch': [len(took(CH, HA)), len(took(CH, SI))], 'bb': len(took(BB, TX)), 'ranks': [rk(CH, PRANK), rk(CH), rk(TX, PRANK), rk(TX)]}))
    elif sys.argv[1] == 'preview':
        picks = [(1, NLEN[1]), (2, NLEN[2]), (3, NLEN[3]), (4, NLEN[4]), (5, NLEN[5]), (6, 1.6), (6, NLEN[6]), (7, NLEN[7])]
        sheet = Image.new('RGB', (270 * 4, 480 * 2), 'white')
        for j, (i, t) in enumerate(picks): sheet.paste(frame(i, t).resize((270, 480)), ((j % 4) * 270, (j // 4) * 480))
        sheet.save(P('prev.jpg'), quality=80); print('ok')
    else:
        i = int(sys.argv[2]) - 1
        render_scene(lambda t: frame(i, t), DUR[i], P('v_%d.mp4' % (i + 1)))
