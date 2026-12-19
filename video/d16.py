# -*- coding: utf-8 -*-
"""16일차 영상(15일차 결과). python3 d16.py info | preview | scene N"""
import sys, os, json, math
sys.path.insert(0, os.path.expanduser('~/land/kit'))
from kit import *
import kit
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
TM = json.load(open(P('times.json')))
NS = 7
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
TX = ID['txe_jexng._.12']; HA = RANK[0]; KY = ID['kyungvely_96']; AR = ID['2diet_ari2']
BITE = took(TX, HA)
PRANK = sorted(PLAND, key=lambda o: (-len(PLAND[o]), o))
OLDR = PRANK.index(TX) + 1; NEWR = RANK.index(TX) + 1
_top = {}
for c in PLAND[KY]: _top[c[0]] = min(_top.get(c[0], 999), c[1])
ADV = [c for c in GROW[KY] if c[0] in _top and _top[c[0]] - 10 <= c[1] < _top[c[0]]]
PIECE = [c for c in GROW[KY] if c not in set(ADV)]
OUTS = [LAND[ID[n]][0] for n in TM.get('outs', []) if n in ID and ID[n] in LAND]
DECIDER = TM.get('decider')
DIRS = {'U': ('위', '위쪽', 'up', 0, -1), 'D': ('아래', '아래쪽', 'down', 0, 1), 'L': ('왼쪽', '왼쪽', 'left', -1, 0), 'R': ('오른쪽', '오른쪽', 'right', 1, 0)}
DIRK = TM['dir']
DKO, DKO2, DEN, DX, DY = DIRS[DIRK]
DJ = '로' if PDIR in 'UD' else '으로'
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 %d까지, 숫자 하나만 써줘!" % S, "New here? Just comment one number, 1 to %d!" % S, TM['s0b'])],
    [("%d일차 결과! 다들 %s%s 쭉 넓혔어." % (DAY, DIRS[PDIR][0], DJ), "Day %d results: everyone pushed %s." % (DAY, DIRS[PDIR][2]), 0), ("1등은 %s칸!" % format(TOP, ','), "First place: %s squares!" % format(TOP, ','), TM['s1b'])],
    [("%d등이던 땅이 1등 땅을 따먹고," % OLDR, "The #%d land took squares from #1" % OLDR, 0), ("하루 만에 %d등이 됐어!" % NEWR, "and jumped to #%d in one day!" % NEWR, TM['s2b'])],
    [("이 땅은 둘로 갈라졌어.", "This land got cut in two.", 0), ("떨어진 조각은 가른 사람이 가져갔어!", "The cut-off piece went to the cutter!", TM['s3b'])],
    [("내일 저녁 6시에, 팔로우 안 한 땅을 정리해!", "Tomorrow 6 PM KST: lands of non-followers get cleared!", 0), ("정리된 땅은 내일 영상에 숫자 댓글을 단 순서대로 가져가.", "They go to whoever comments a number first on tomorrow's reel.", TM['s4b'])],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0), ("이번에는 %d등이 정했어!" % NEWR, "Picked by our #%d, @%s!" % (NEWR, DECIDER), TM['s5b'])],
    [("땅이 있는 사람은 1부터 10까지!", "Have land? Comment 1 to 10!", 0), ("그리고 팔로우해야 땅이 유지돼!", "And follow us to keep your land!", TM['s6b'])],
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
    if t < T2: jheader(d, '거인 사냥 · Giant slayer', '1등 땅을 따먹었어!', 0.0, t)
    else: jheader(d, '하루 만에 · In one day', '%d등 → %d등!' % (OLDR, NEWR), T2, t)
    v = lerp_view(WV, zoom_to(LAND[TX] + BITE, 110), ease(prog(t, 0.05, 0.8)))
    k = ease(prog(t, 0.9, 2.1))
    cells = grown(k, only=TX)
    if k >= 1:
        pr = 0.5 + 0.5 * math.sin(t * 9)
        for c in BITE: cells[c] = mix(color_of(TX), PANEL, 0.3 * pr)
    draw_map(img, v, cells)
    x0, y0, x1, y1 = box(LAND[TX])
    cx, cy = v.px(x0, y1)
    tag(d, cx + 20, cy - 60, '@%s  %s칸 → %s칸' % (NAME[TX], format(len(PLAND[TX]), ','), format(len(LAND[TX]), ',')), prog(t, 0.5, 0.8), 1, F('Bold', 36))
    kk = prog(t, 2.1, 2.4)
    if kk > 0:
        qx0, qy0, qx1, qy1 = box(BITE); qa = v.px(qx0, qy0); qb = v.px(qx1, qy1)
        d.rounded_rectangle((qa[0] - 5, qa[1] - 5, qb[0] + 5, qb[1] + 5), 8, outline=INK, width=5)
        tag(d, qa[0] + 10, qa[1] - 44, '1등 @%s 땅 %d칸' % (NAME[HA], len(BITE)), kk, 1, F('Bold', 34), fill=ACCENT)
    below(d, t, 1.2, '겹치면 작은 땅이 따먹어', 'When lands overlap, the smaller one takes it')
    return img

def s3(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s3b']
    if t < T2: jheader(d, '땅 가르기 · Cut in two', '땅이 둘로 갈라졌어!', 0.0, t)
    else: jheader(d, '떨어진 조각 · The cut-off piece', '%d칸은 가른 사람 몫!' % len(PIECE), T2, t)
    v = lerp_view(WV, zoom_to(PLAND[AR] + LAND[KY], 90), ease(prog(t, 0.05, 0.8)))
    k = ease(prog(t, 0.8, 1.7)); n = int(len(set(c[1] for c in ADV)) * k + 1e-6)
    ys = sorted(set(c[1] for c in ADV), reverse=True)
    cells = dict(PCELLS)
    for o in GROW:
        if o in (KY,): continue
        for c in GROW[o]:
            if pg[c[1] * S + c[0]] == AR or c in set(LAND[o]) and k >= 1: cells[c] = color_of(o)
    for c in ADV:
        if ys.index(c[1]) < n: cells[c] = color_of(KY)
    k2 = ease(prog(t, T2, T2 + 0.6)); pr = 0.5 + 0.5 * math.sin(t * 9)
    for c in PIECE:
        base = mix(color_of(AR), color_of(KY), k2)
        cells[c] = mix(base, PANEL, 0.3 * pr) if t > 1.7 else color_of(AR)
    draw_map(img, v, cells)
    x0, y0, x1, y1 = box(LAND[AR])
    cx, cy = v.px(x0, y1)
    tag(d, cx + 20, cy - 60, '@%s  %s칸 → %s칸' % (NAME[AR], format(len(PLAND[AR]), ','), format(len(LAND[AR]), ',')), prog(t, 0.5, 0.8), 1, F('Bold', 36))
    kk = prog(t, 1.7, 2.0)
    if kk > 0:
        qx0, qy0, qx1, qy1 = box(PIECE); qa = v.px(qx0, qy0); qb = v.px(qx1, qy1)
        d.rounded_rectangle((qa[0] - 5, qa[1] - 5, qb[0] + 5, qb[1] + 5), 8, outline=INK, width=5)
        tag(d, qa[0] + 10, qb[1] + 44, ('@%s  +%d' % (NAME[KY], len(PIECE))) if t >= T2 else '떨어진 조각 %d칸' % len(PIECE), kk, 1, F('Bold', 34), fill=ACCENT)
    below(d, t, 1.2, '갈라지면 큰 쪽만 남아', 'When land is split, only the bigger part stays')
    return img

def s3b(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s4b']
    jheader(d, '내일 저녁 6시 · Sunday 6 PM KST', '팔로우 안 한 땅 정리!', 0.0, t)
    draw_map(img, WV, {p: mix(c, EMPTY, 0.55) for p, c in CELLS.items()}, show_special=False)
    for j, c in enumerate(OUTS):
        kk = prog(t, 0.5 + 0.2 * j, 0.8 + 0.2 * j)
        if kk <= 0: continue
        cx, cy = WV.px(c[0] + 0.5, c[1] + 0.5); r = 26 + 10 * math.sin(t * 6 + j)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ACCENT, width=7)
        d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=ACCENT)
    wob = 1 + 0.03 * math.sin(t * 7)
    pill(d, W / 2, MAP_Y + 170, '내일 저녁 6시', INK, J(84), prog(t, 0.2, 0.55))
    pill(d, W / 2, MAP_Y + 340, '팔로우 안 한 땅 정리!', ACCENT, J(92 * wob), prog(t, 0.9, 1.25))
    pill(d, W / 2, MAP_Y + 470, 'Not following? Your land gets cleared', PANEL, F('Bold', 36), prog(t, 1.1, 1.4), fg=INK)
    k3 = prog(t, T2, T2 + 0.35)
    pill(d, W / 2, MAP_Y + 660, '정리된 땅은 댓글 순서대로', INK, J(66), k3)
    pill(d, W / 2, MAP_Y + 760, "First to comment a number on tomorrow's reel gets it", PANEL, F('Bold', 32), k3, fg=INK)
    below(d, t, 0.6, '지금 팔로우하면 땅이 유지돼', 'Follow @ddang.game now to keep your land')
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
    T2 = LEAD + TM['s5b']
    pill(d, W / 2, MAP_Y + 100, '%d등 @%s 가 정했어!' % (NEWR, DECIDER), INK, F('Black', 46), prog(t, T2, T2 + 0.35))
    return img

def s5(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s6b']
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

SC = [s0, s1, s2, s3, s3b, s4, s5]
def frame(i, t):
    img = SC[i](t); draw_cap(img, CAPS[i], NLEN[i], LEAD, t); return img

if __name__ == '__main__':
    if sys.argv[1] == 'info':
        print(json.dumps({'dur': DUR, 'nlen': NLEN, 'lead': LEAD, 'total': sum(DUR), 'top': TOP, 'bite': len(BITE), 'oldr': OLDR, 'newr': NEWR, 'adv': len(ADV), 'piece': len(PIECE), 'outs': OUTS, 'win': [WV.vx, WV.vy, WV.span]}))
    elif sys.argv[1] == 'preview':
        picks = [(1, NLEN[1]), (2, 2.0), (2, NLEN[2]), (3, 1.9), (3, NLEN[3]), (4, 1.6), (4, NLEN[4]), (5, NLEN[5])]
        sheet = Image.new('RGB', (270 * 4, 480 * 2), 'white')
        for j, (i, t) in enumerate(picks): sheet.paste(frame(i, t).resize((270, 480)), ((j % 4) * 270, (j // 4) * 480))
        sheet.save(P('prev.jpg'), quality=80); print('ok')
    else:
        i = int(sys.argv[2]) - 1
        render_scene(lambda t: frame(i, t), DUR[i], P('v_%d.mp4' % (i + 1)))
