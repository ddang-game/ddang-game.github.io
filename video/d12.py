# -*- coding: utf-8 -*-
"""12일차 영상(11일차 결과). python3 d12.py info | preview | scene N"""
import sys, os, json, math
sys.path.insert(0, os.path.expanduser('~/land/kit'))
from kit import *
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
TM = json.load(open(P('times.json')))
NS = 7
NLEN = [wav_len(P('s%d.wav' % i)) for i in range(1, NS + 1)]
LEAD, TAIL = 0.25, 0.35
DUR = [round((LEAD + n + TAIL) * FPS) / FPS for n in NLEN]
DUR[-1] += 1.0
pst, pg, PLAND = load_state(P('prev.json'), False)
st, g, LAND = load_state(P('cur.json'))
DAY = st['day']
NAME = {p['id']: p['name'] for p in st['players']}
ID = {v: k for k, v in NAME.items()}
HIST = st['history'][-1]
PDIR = HIST['direction']
CELLS = {c: color_of(o) for o, cs in LAND.items() for c in cs}
PCELLS = {c: color_of(o) for o, cs in PLAND.items() for c in cs}
GROW = {o: sorted(set(LAND[o]) - set(PLAND.get(o, []))) for o in LAND if o in PLAND and set(LAND[o]) - set(PLAND[o])}
NGROW = sum(1 for o in GROW if len(LAND[o]) > len(PLAND[o]))
RANK = sorted(LAND, key=lambda o: (-len(LAND[o]), o))
TOP = len(LAND[RANK[0]])
EV = HIST['events']
CAVE = [e for e in EV if e['type'] == 'cave'][0]
CA, CB = (CAVE['from'][0] - 1, CAVE['from'][1] - 1), (CAVE['to'][0] - 1, CAVE['to'][1] - 1)
CV = CAVE['player']
PX = ID['sppppio']
VT = [e for e in EV if e['type'] == 'vault'][0]; PR = [e for e in EV if e['type'] == 'prison'][0]
DECIDER = TM.get('decider')
DIRS = {'U': ('위', '위쪽', 'up', 0, -1), 'D': ('아래', '아래쪽', 'down', 0, 1), 'L': ('왼쪽', '왼쪽', 'left', -1, 0), 'R': ('오른쪽', '오른쪽', 'right', 1, 0)}
DIRK = TM['dir']
DKO, DKO2, DEN, DX, DY = DIRS[DIRK]
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 100까지, 숫자 하나만 써줘!", "New here? Just comment one number, 1 to 100!", TM['s0b'])],
    [("%d일차 결과! 다들 왼쪽으로 쭉 넓혔어." % DAY, "Day %d results: everyone pushed left." % DAY, 0), ("1등은 %s칸!" % format(TOP, ','), "First place: %s squares!" % format(TOP, ','), TM['s1b'])],
    [("처음으로 동굴이 열렸어!", "A cave opened for the first time!", 0), ("동굴에 딱 도착하면, 반대편 동굴에서도 땅이 생겨.", "Land exactly on a cave and you get land at its twin.", TM['s2b'])],
    [("땅을 다 잃었던 사람이 %d칸으로 부활!" % len(LAND[PX]), "Once at zero, now back with %d squares!" % len(LAND[PX]), 0), ("첫 불사조야.", "Our first Phoenix.", TM['s3b'])],
    [("금고도 하나 열렸고,", "A vault was opened too,", 0), ("? 칸은 또 감옥이었어!", "and a ? square was a jail again!", TM['s4x'])],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0), ("불사조가 정했어!", "Picked by our Phoenix, @%s!" % NAME[PX], TM['s4b'])],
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

def s0(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s0b']
    jheader(d, '댓글 참여 게임 · Comment game', '땅따먹기 할 사람?', 0.0, t)
    draw_map(img, View(0, 0, 100), {p: mix(c, EMPTY, 0.45) for p, c in CELLS.items()}, vault_pulse=(t * 0.9) % 1.0, cave_pulse=(t * 0.9 + 0.5) % 1.0)
    wob = 1 + 0.03 * math.sin(t * 7)
    pill(d, W / 2, MAP_Y + 150, '처음 온 사람은', INK, J(70), prog(t, T2 - 0.1, T2 + 0.25))
    pill(d, W / 2, MAP_Y + 330, '댓글에 숫자 하나!', ACCENT, J(104 * wob), prog(t, T2 + 0.5, T2 + 0.85))
    EX = ['34', '7', '62', '100', '45', '88', '21', '5', '93']
    ek = prog(t, T2 + 0.9, T2 + 1.2)
    if ek > 0:
        tt = max(0, t - T2 - 0.9); j = int(tt / 0.42); ph = (tt % 0.42) / 0.42
        pill(d, W / 2, MAP_Y + 540, '예)  ' + EX[j % len(EX)], PANEL, J(96 * (1 + 0.10 * (1 - clamp(ph / 0.3)))), ek, fg=INK)
    pill(d, W / 2, MAP_Y + 690, '1부터 100까지 아무 숫자나', PANEL, J(48), prog(t, T2 + 1.1, T2 + 1.4), fg=MUTED)
    kk = prog(t, T2 + 0.6, T2 + 0.9)
    pill(d, W / 2, BELOW + 30, '그 줄에 내 땅이 생겨', INK, J(58), kk)
    text_c(d, (W / 2, BELOW + 104), 'New here? Comment one number, 1 to 100', F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
    return img

def ring(d, cx, cy, t, col=ACCENT, r0=20, j=0):
    pr = (t * 1.2 + j * 0.3) % 1.0; rr = r0 + 40 * pr
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=mix(col, PANEL, pr), width=5)

def s1(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s1b']
    if t < T2: jheader(d, '%d일차 결과 · Day %d' % (DAY, DAY), '다들 %s으로!' % DIRS[PDIR][0], 0.0, t)
    else: jheader(d, '지금 1등 · First place', '%s칸!' % format(TOP, ','), T2, t)
    v = View(0, 0, 100)
    draw_map(img, v, grown(ease(prog(t, 0.5, 2.0))))
    kk = prog(t, 1.7, 2.0)
    if kk > 0 and t < T2:
        for o, cs in GROW.items():
            n = len(LAND[o]) - len(PLAND[o])
            if n < 100: continue
            cx, cy = v.px(sum(c[0] for c in cs) / len(cs) + 0.5, sum(c[1] for c in cs) / len(cs) + 0.5)
            text_c(d, (cx, cy), '+%d' % n, J(46 * pop(kk)), PANEL)
    k2 = prog(t, T2, T2 + 0.35)
    if k2 > 0:
        big = [c for c in LAND[RANK[0]] if c[1] >= 55]
        cx, cy = v.px(min(c[0] for c in big), max(c[1] for c in big) + 1)
        tag(d, cx - 26, cy - 60, '1등 @%s' % NAME[RANK[0]], k2, 1, F('Bold', 38), fill=ACCENT)
    kk = prog(t, 0.4, 0.7)
    pill(d, W / 2, BELOW + 30, '어제 방향  %s' % DIRS[PDIR][0], ACCENT, J(60), kk)
    text_c(d, (W / 2, BELOW + 104), '%d players grew their land' % NGROW, F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
    return img

def s2(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s2b']
    if t < T2: jheader(d, '동굴 · Cave', '처음으로 동굴이 열렸어!', 0.0, t)
    else: jheader(d, '동굴 · Cave', '반대편에도 땅이!', T2, t)
    SP = 40
    va = View(clamp(CA[0] + 0.5 - SP / 2, 0, 100 - SP), clamp(CA[1] + 0.5 - SP / 2, 0, 100 - SP), SP)
    if t < T2: v = lerp_view(View(0, 0, 100), va, ease(prog(t, 0.05, 0.8)))
    else: v = lerp_view(va, View(0, 0, 100), ease(prog(t, T2, T2 + 0.7)))
    k = ease(prog(t, 0.8, 1.9))
    cells = dict(PCELLS)
    for c, col in grown(k, only=CV).items():
        if col == color_of(CV): cells[c] = col
    if t < T2 + 0.9: cells.pop(CB, None)
    else: cells[CB] = color_of(CV)
    draw_map(img, v, cells, cave_pulse=(t * 1.1) % 1.0)
    ax, ay = v.px(CA[0] + 0.5, CA[1] + 0.5); bx, by = v.px(CB[0] + 0.5, CB[1] + 0.5)
    if t < T2:
        if k >= 1: ring(d, ax, ay, t)
        tag(d, ax, ay + 70, '@%s  동굴 도착!' % NAME[CV], prog(t, 1.9, 2.2), 1, F('Bold', 38), fill=ACCENT)
    else:
        kl = ease(prog(t, T2 + 0.5, T2 + 1.1))
        if kl > 0:
            n = 26
            for i in range(int(n * kl)):
                if i % 2: continue
                x0, y0 = ax + (bx - ax) * i / n, ay + (by - ay) * i / n
                x1, y1 = ax + (bx - ax) * (i + 1) / n, ay + (by - ay) * (i + 1) / n
                d.line((x0, y0, x1, y1), fill=INK, width=7)
        ring(d, ax, ay, t)
        if t > T2 + 0.9:
            ring(d, bx, by, t, j=1)
            tag(d, bx, by - 60, '@%s 땅이 여기에도!' % NAME[CV], prog(t, T2 + 1.0, T2 + 1.3), -1, F('Bold', 36), fill=ACCENT)
    kk = prog(t, 1.2, 1.55)
    pill(d, W / 2, BELOW + 30, '동굴에 딱 도착하면 반대편으로', INK, J(54), kk)
    text_c(d, (W / 2, BELOW + 104), 'Land exactly on a cave to pop out at its twin', F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
    return img

def s3(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s3b']
    if t < T2: jheader(d, '부활 · Comeback', '0칸에서 %d칸으로!' % len(LAND[PX]), 0.0, t)
    else: jheader(d, '새 패치 · New badge', '첫 불사조!', T2, t)
    xs = [c[0] for c in LAND[PX]]; ys = [c[1] for c in LAND[PX]]
    SP = 54
    v = lerp_view(View(0, 0, 100), View(100 - SP, 100 - SP, SP), ease(prog(t, 0.05, 0.8)))
    k = ease(prog(t, 0.8, 2.0))
    cells = dict(PCELLS)
    for c, col in grown(k, only=PX).items():
        if col == color_of(PX): cells[c] = col
    draw_map(img, v, cells)
    cx, cy = v.px(min(xs), min(ys))
    tag(d, cx, cy - 44, '@%s  %d칸 → %d칸' % (NAME[PX], len(PLAND[PX]), int(len(PLAND[PX]) + (len(LAND[PX]) - len(PLAND[PX])) * k)), prog(t, 0.5, 0.8), 1, F('Bold', 38), fill=ACCENT)
    k3 = prog(t, T2, T2 + 0.35)
    pill(d, W / 2, MAP_Y + 130, '불사조  Phoenix', INK, J(72 * (1 + 0.03 * math.sin(t * 8))), k3)
    kk = prog(t, 1.2, 1.55)
    pill(d, W / 2, BELOW + 30, '땅을 다 잃어도 다시 100칸 넘으면', INK, J(52), kk)
    text_c(d, (W / 2, BELOW + 104), 'Lose it all, climb back past 100: Phoenix', F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
    return img

def s3b(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s4x']
    if t < T2: jheader(d, '금고 · Vault', '금고가 열렸어!', 0.0, t)
    else: jheader(d, '? 칸 · Mystery', '또 감옥!', T2, t)
    v = View(0, 0, 100)
    draw_map(img, v, {p: mix(c, EMPTY, 0.45) for p, c in CELLS.items()})
    vx, vy = v.px(VT['at'][0] - 0.5, VT['at'][1] - 0.5)
    k1 = prog(t, 0.3, 0.6)
    if k1 > 0:
        ring(d, vx, vy, t); mark(d, v, VT['at'][0] - 1, VT['at'][1] - 1, 'vault', 16)
        tag(d, vx, vy + 60, '@%s  금고 열었어!' % NAME[VT['player']], k1, 1 if VT['at'][0] < 50 else -1, F('Bold', 36), fill=ACCENT)
    px_, py_ = v.px(PR['at'][0] - 0.5, PR['at'][1] - 0.5)
    k2 = prog(t, T2, T2 + 0.3)
    if k2 > 0:
        ring(d, px_, py_, t, INK, j=1); mark(d, v, PR['at'][0] - 1, PR['at'][1] - 1, 'myst', 16)
        tag(d, px_, py_ + 60, '@%s  감옥! 하루 쉬어' % NAME[PR['player']], k2, 1 if PR['at'][0] < 50 else -1, F('Bold', 36))
    kk = prog(t, 0.4, 0.7)
    pill(d, W / 2, BELOW + 30, '금고 2개, ? 칸 %d개 남았어' % len(st['specials'].get('mystery', [])), INK, J(56), kk)
    text_c(d, (W / 2, BELOW + 104), '2 vaults and %d ? squares are left' % len(st['specials'].get('mystery', [])), F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
    return img

def s4(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    jheader(d, '%d일차 · Day %d' % (DAY + 1, DAY + 1), '오늘 방향은 %s!' % DKO, 0.0, t)
    draw_map(img, View(0, 0, 100), {p: mix(c, EMPTY, 0.35) for p, c in CELLS.items()})
    k = prog(t, 0.2, 0.6)
    if k > 0:
        slide = 46 * math.sin(max(0, t - 0.6) * 5.0)
        cx, cy = W / 2 + DX * slide, MAP_Y + MAP_S / 2 + DY * slide
        L = (520 if DX else 440) * pop(k)
        big_arrow(d, cx + 10, cy + 12, DX, DY, L, (200, 208, 200))
        big_arrow(d, cx, cy, DX, DY, L, ACCENT)
    pill(d, W / 2, BELOW + 45, 'Today: %s' % DEN.upper(), INK, J(64), prog(t, 0.5, 0.8))
    T2 = LEAD + TM['s4b']
    pill(d, W / 2, MAP_Y + 100, '불사조 @%s 가 정했어!' % NAME[PX], INK, F('Black', 46), prog(t, T2, T2 + 0.35))
    return img

def s5(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s5b']
    jheader(d, '땅 주인은 · Landowners', '숫자 하나, 1~10!', 0.0, t)
    draw_map(img, View(0, 0, 100), {p: mix(c, EMPTY, 0.55) for p, c in CELLS.items()}, vault_pulse=(t * 0.9) % 1.0, cave_pulse=(t * 0.9 + 0.5) % 1.0)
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
        print(json.dumps({'dur': DUR, 'nlen': NLEN, 'lead': LEAD, 'total': sum(DUR), 'top': TOP, 'px': [len(PLAND[PX]), len(LAND[PX])], 'cave': [CA, CB, NAME[CV]]}))
    elif sys.argv[1] == 'preview':
        picks = [(1, 2.3), (1, NLEN[1]), (2, 2.4), (2, NLEN[2]), (3, NLEN[3]), (4, 1.4), (4, NLEN[4]), (5, NLEN[5])]
        sheet = Image.new('RGB', (270 * 4, 480 * 2), 'white')
        for j, (i, t) in enumerate(picks): sheet.paste(frame(i, t).resize((270, 480)), ((j % 4) * 270, (j // 4) * 480))
        sheet.save(P('prev.jpg'), quality=80); print('ok')
    else:
        i = int(sys.argv[2]) - 1
        render_scene(lambda t: frame(i, t), DUR[i], P('v_%d.mp4' % (i + 1)))
