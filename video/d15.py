# -*- coding: utf-8 -*-
"""15일차 영상(14일차 결과). python3 d13.py info | preview | scene N"""
import sys, os, json, math
sys.path.insert(0, os.path.expanduser('~/land/kit'))
from kit import *
import kit
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
TM = json.load(open(P('times.json')))
NS = 6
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
SI = ID['si_wox3']
EATERS = [(o, took(o, SI)) for o in LAND if o != SI and len(took(o, SI)) >= 30]
EATERS.sort(key=lambda x: -len(x[1]))
LOST = sum(len(cs) for o in LAND if o != SI for cs in [took(o, SI)])
CLUB = [o for o in RANK if len(LAND[o]) >= 1000]
NEWCLUB = [o for o in CLUB if len(PLAND.get(o, [])) < 1000]
DECIDER = TM.get('decider')
DIRS = {'U': ('위', '위쪽', 'up', 0, -1), 'D': ('아래', '아래쪽', 'down', 0, 1), 'L': ('왼쪽', '왼쪽', 'left', -1, 0), 'R': ('오른쪽', '오른쪽', 'right', 1, 0)}
DIRK = TM['dir']
DKO, DKO2, DEN, DX, DY = DIRS[DIRK]
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 %d까지, 숫자 하나만 써줘!" % S, "New here? Just comment one number, 1 to %d!" % S, TM['s0b'])],
    [("%d일차 결과! 다들 아래로 쭉 넓혔어." % DAY, "Day %d results: everyone pushed down." % DAY, 0), ("1등은 %s칸!" % format(TOP, ','), "First place: %s squares!" % format(TOP, ','), TM['s1b'])],
    [("6일 동안 1등이던 땅이,", "The land that led for six days", 0), ("하루에 %d칸을 따먹혔어!" % LOST, "lost %d squares in a single day!" % LOST, TM['s2b'])],
    [("1,000칸을 넘긴 사람은 이제 %d명이야!" % len(CLUB), "%d players are now past 1,000 squares!" % len(CLUB), 0)],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0), ("이번에는 1등이 정했어!", "Picked by our #1, @%s!" % DECIDER, TM['s4b'])],
    [("땅이 있는 사람은 1부터 10까지!", "Have land? Comment 1 to 10!", 0), ("그리고 팔로우해야 땅이 유지돼!", "And follow us to keep your land!", TM['s5b'])],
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
    else: jheader(d, '지금 1등 · First place', '%s칸!' % format(TOP, ','), T2, t)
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

def s2(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s2b']
    if t < T2: jheader(d, '전 1등 · Former #1', '6일 동안 1등이었는데', 0.0, t)
    else: jheader(d, '하루 만에 · In one day', '-%d칸!' % LOST, T2, t)
    v = lerp_view(WV, zoom_to(PLAND[SI], 90), ease(prog(t, 0.05, 0.8)))
    k = ease(prog(t, 0.9, 2.2))
    cells = dict(PCELLS)
    for o, cs in EATERS:
        for c, col in grown(k, only=o).items():
            if col == color_of(o): cells[c] = col
    if k >= 1:
        pr = 0.5 + 0.5 * math.sin(t * 9)
        for o, cs in EATERS:
            for c in cs: cells[c] = mix(color_of(o), PANEL, 0.28 * pr)
    draw_map(img, v, cells)
    x0, y0, x1, y1 = box(PLAND[SI])
    cx, cy = v.px(x0, y1)
    tag(d, cx + 20, cy - 60, '@%s  %s칸 → %s칸' % (NAME[SI], format(len(PLAND[SI]), ','), format(len(LAND[SI]), ',')), prog(t, 0.5, 0.8), 1, F('Bold', 36))
    for j, (o, cs) in enumerate(EATERS):
        kk = prog(t, T2 + 0.25 * j, T2 + 0.3 + 0.25 * j)
        if kk <= 0: continue
        qx0, qy0, qx1, qy1 = box(cs); qa = v.px(qx0, qy0); qb = v.px(qx1, qy1)
        d.rounded_rectangle((qa[0] - 5, qa[1] - 5, qb[0] + 5, qb[1] + 5), 8, outline=INK, width=5)
        tag(d, qa[0] + 10, qa[1] + 44, '@%s  +%d' % (NAME[o], len(cs)), kk, 1, F('Bold', 34), fill=ACCENT)
    below(d, t, 1.2, '겹치면 작은 땅이 따먹어', 'When lands overlap, the smaller one takes it')
    return img

def s3(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    jheader(d, '1,000칸 클럽 · 1,000 Club', '이제 %d명!' % len(CLUB), 0.0, t)
    cells = {p: mix(c, EMPTY, 0.55) for p, c in CELLS.items()}
    for o in CLUB:
        for c in LAND[o]: cells[c] = color_of(o)
    draw_map(img, WV, cells, show_special=False)
    for j, o in enumerate(CLUB):
        kk = prog(t, 0.4 + 0.45 * j, 0.7 + 0.45 * j)
        new = o in NEWCLUB
        pill(d, W / 2, MAP_Y + 150 + 150 * j, '%d등 @%s  %s칸%s' % (j + 1, NAME[o], format(len(LAND[o]), ','), '  NEW' if new else ''), ACCENT if new else INK, F('Black', 44), kk)
    below(d, t, 0.5, '새로 넘은 사람 %d명' % len(NEWCLUB), '%d players joined the 1,000 Club today' % len(NEWCLUB))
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
    T2 = LEAD + TM['s4b']
    pill(d, W / 2, MAP_Y + 100, '1등 @%s 가 정했어!' % DECIDER, INK, F('Black', 46), prog(t, T2, T2 + 0.35))
    return img

def s5(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s5b']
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

SC = [s0, s1, s2, s3, s4, s5]
def frame(i, t):
    img = SC[i](t); draw_cap(img, CAPS[i], NLEN[i], LEAD, t); return img

if __name__ == '__main__':
    if sys.argv[1] == 'info':
        print(json.dumps({'dur': DUR, 'nlen': NLEN, 'lead': LEAD, 'total': sum(DUR), 'top': TOP, 'lost': LOST, 'eaters': [(NAME[o], len(cs)) for o, cs in EATERS], 'club': [NAME[o] for o in CLUB], 'new': [NAME[o] for o in NEWCLUB], 'win': [WV.vx, WV.vy, WV.span]}))
    elif sys.argv[1] == 'preview':
        picks = [(0, NLEN[0]), (1, 2.4), (1, NLEN[1]), (2, 2.3), (2, NLEN[2]), (3, NLEN[3]), (4, NLEN[4]), (5, NLEN[5] + 0.3)]
        sheet = Image.new('RGB', (270 * 4, 480 * 2), 'white')
        for j, (i, t) in enumerate(picks): sheet.paste(frame(i, t).resize((270, 480)), ((j % 4) * 270, (j // 4) * 480))
        sheet.save(P('prev.jpg'), quality=80); print('ok')
    else:
        i = int(sys.argv[2]) - 1
        render_scene(lambda t: frame(i, t), DUR[i], P('v_%d.mp4' % (i + 1)))
