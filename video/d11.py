# -*- coding: utf-8 -*-
"""11일차 영상(10일차 결과). python3 d11.py info | preview | scene N"""
import sys, os, json, math
sys.path.insert(0, os.path.expanduser('~/land/kit'))
from kit import *
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
TM = json.load(open(P('times.json')))
NS = 6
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
GROW = {o: sorted(set(LAND[o]) - set(PLAND.get(o, []))) for o in LAND if o in PLAND and len(LAND[o]) > len(PLAND[o])}
RANK = sorted(LAND, key=lambda o: (-len(LAND[o]), o))
TOP = len(LAND[RANK[0]])
SI, CH = RANK[0], ID['99_ch4n']
CAPT = [c for c in LAND[CH] if pg[c[1] * 100 + c[0]] == SI]
GRANTS = [(e['x'] - 1, e['y'] - 1, e['player']) for e in HIST['events'] if e['type'] == 'grant']
DIRS = {'U': ('위', '위쪽', 'up', 0, -1), 'D': ('아래', '아래쪽', 'down', 0, 1), 'L': ('왼쪽', '왼쪽', 'left', -1, 0), 'R': ('오른쪽', '오른쪽', 'right', 1, 0)}
DIRK = TM['dir']
DKO, DKO2, DEN, DX, DY = DIRS[DIRK]
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 100까지, 숫자 하나만 써줘!", "New here? Just comment one number, 1 to 100!", TM['s0b'])],
    [("%d일차 결과! 다들 아래로 쭉 넓혔어." % DAY, "Day %d results: everyone pushed down." % DAY, 0), ("그리고 드디어, 1,000칸 돌파!", "And finally, someone passed 1,000 squares!", TM['s1b'])],
    [("그런데 6등이 1등 땅을 따먹었어!", "But 6th place took land from 1st place!", 0), ("무려 %d칸이나!" % len(CAPT), "A whole %d squares!" % len(CAPT), TM['s2b'])],
    [("정리된 땅 %d칸은, 숫자 먼저 단 %d명이 가져갔어!" % (len(GRANTS), len(GRANTS)), "The %d cleared lands went to the first %d to comment!" % (len(GRANTS), len(GRANTS)), 0)],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0), ("이번에는 운영자가 정했어.", "Picked by the host this time.", TM['s4b'])],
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

def s1(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s1b']
    if t < T2: jheader(d, '%d일차 결과 · Day %d' % (DAY, DAY), '다들 %s로!' % DIRS[PDIR][0], 0.0, t)
    else: jheader(d, '지금 1등 · First place', '첫 1,000칸 돌파!', T2, t)
    v = View(0, 0, 100)
    draw_map(img, v, grown(ease(prog(t, 0.5, 2.0))))
    kk = prog(t, 1.7, 2.0)
    if kk > 0 and t < T2:
        for o, cs in GROW.items():
            n = len(LAND[o]) - len(PLAND[o])
            if n < 50: continue
            cx, cy = v.px(sum(c[0] for c in cs) / len(cs) + 0.5, sum(c[1] for c in cs) / len(cs) + 0.5)
            text_c(d, (cx, cy), '+%d' % n, J(46 * pop(kk)), PANEL)
    k2 = prog(t, T2, T2 + 0.35)
    if k2 > 0:
        big = [c for c in LAND[SI] if c[1] >= 55]
        cx, cy = v.px(min(c[0] for c in big), min(c[1] for c in big))
        tag(d, cx - 26, cy - 44, '1등 @%s  %s칸' % (NAME[SI], format(TOP, ',')), k2, 1, F('Bold', 38), fill=ACCENT)
    kk = prog(t, 0.4, 0.7)
    pill(d, W / 2, BELOW + 30, '어제 방향  %s' % DIRS[PDIR][0], ACCENT, J(60), kk)
    text_c(d, (W / 2, BELOW + 104), '%d players grew their land' % len(GROW), F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
    return img

def s2(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['s2b']
    jheader(d, '작은 땅의 반격 · Payback', '6등이 1등 땅을!', 0.0, t)
    xs = [c[0] for c in CAPT]; ys = [c[1] for c in CAPT]
    mx, my = (min(xs) + max(xs) + 1) / 2, (min(ys) + max(ys) + 1) / 2
    SP = 44
    v = lerp_view(View(0, 0, 100), View(clamp(mx - SP / 2, 0, 100 - SP), clamp(my - SP / 2, 0, 100 - SP), SP), ease(prog(t, 0.05, 0.8)))
    k = ease(prog(t, 0.8, 1.9))
    cells = dict(PCELLS)
    for c, col in grown(k, only=CH).items():
        if col == color_of(CH) or c in CAPT and k > 0: cells[c] = col
    if k >= 1:
        pr = 0.5 + 0.5 * math.sin(t * 9)
        for c in CAPT: cells[c] = mix(color_of(CH), PANEL, 0.30 * pr)
    draw_map(img, v, cells)
    pb = [c for c in PLAND[CH] if abs(c[0] - mx) < 30 and abs(c[1] - my) < 30]
    cx, cy = v.px(min(c[0] for c in pb), min(c[1] for c in pb))
    tag(d, cx, cy - 40, '6등 @%s' % NAME[CH], prog(t, 0.5, 0.8), 1, F('Bold', 38), fill=ACCENT)
    cx2, cy2 = v.px(min(c[0] for c in LAND[SI] if c[1] > my), max(ys) + 9)
    tag(d, cx2, cy2, '1등 @%s' % NAME[SI], prog(t, 0.6, 0.9), 1, F('Bold', 38))
    if k >= 1:
        x0, y0 = v.px(min(xs), min(ys)); x1, y1 = v.px(max(xs) + 1, max(ys) + 1)
        d.rounded_rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), 10, outline=ACCENT, width=7)
    k3 = prog(t, T2, T2 + 0.35)
    if k3 > 0:
        x1, y1 = v.px(max(xs) + 1, max(ys) + 1)
        pill(d, min(x1, MAP_X + MAP_S - 190), y1 + 70, '%d칸 따먹음!' % len(CAPT), ACCENT, J(64 * (1 + 0.03 * math.sin(t * 8))), k3)
    kk = prog(t, 1.2, 1.55)
    pill(d, W / 2, BELOW + 30, '겹치면 작은 땅이 따먹어', INK, J(58), kk)
    text_c(d, (W / 2, BELOW + 104), 'When lands overlap, the smaller one takes it', F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
    return img

def s3(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    jheader(d, '정리된 땅 · Cleared land', '%d칸의 새 주인!' % len(GRANTS), 0.0, t)
    v = View(0, 0, 100)
    draw_map(img, v, {p: mix(c, EMPTY, 0.5) for p, c in CELLS.items()}, show_special=False)
    fnt = F('Bold', 32); placed = []
    for j, (x, y, o) in enumerate(GRANTS):
        k = prog(t, 0.35 + 0.33 * j, 0.65 + 0.33 * j)
        cx, cy = v.px(x + 0.5, y + 0.5); side = -1 if x > 50 else 1
        ty = cy
        while any(abs(ty - py) < 62 and ps == side for py, ps in placed): ty += 62
        placed.append((ty, side))
        if k <= 0: continue
        r = 15 * pop(k); pr = (t * 1.2 + j * 0.13) % 1.0; rr = r + 26 * pr
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=mix(ACCENT, PANEL, pr), width=4)
        d.ellipse((cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), fill=PANEL)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color_of(o))
        if abs(ty - cy) > 1: d.line((cx, cy + r, cx + side * 30, ty), fill=INK, width=3)
        tag(d, cx, ty, '%d. @%s' % (j + 1, NAME[o]), k, side, fnt, fill=INK)
    kk = prog(t, 0.4, 0.7)
    pill(d, W / 2, BELOW + 30, '숫자 먼저 단 %d명이 하나씩' % len(GRANTS), ACCENT, J(58), kk)
    text_c(d, (W / 2, BELOW + 104), 'The first %d landowners to comment got one each' % len(GRANTS), F('Bold', 34), mix(PAPER, MUTED, ease_out(kk)))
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
    pill(d, W / 2, MAP_Y + 100, '운영자가 정했어!', INK, F('Black', 50), prog(t, T2, T2 + 0.35))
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

SC = [s0, s1, s2, s3, s4, s5]
def frame(i, t):
    img = SC[i](t); draw_cap(img, CAPS[i], NLEN[i], LEAD, t); return img

if __name__ == '__main__':
    if sys.argv[1] == 'info':
        print(json.dumps({'dur': DUR, 'nlen': NLEN, 'lead': LEAD, 'total': sum(DUR), 'capt': len(CAPT), 'grants': [NAME[o] for _, _, o in GRANTS], 'top': TOP}))
    elif sys.argv[1] == 'preview':
        picks = [(0, NLEN[0]), (1, 2.3), (1, NLEN[1]), (2, 1.5), (2, NLEN[2]), (3, NLEN[3]), (4, NLEN[4]), (5, NLEN[5] + 0.3)]
        sheet = Image.new('RGB', (270 * 4, 480 * 2), 'white')
        for j, (i, t) in enumerate(picks): sheet.paste(frame(i, t).resize((270, 480)), ((j % 4) * 270, (j // 4) * 480))
        sheet.save(P('prev.jpg'), quality=80); print('ok')
    else:
        i = int(sys.argv[2]) - 1
        render_scene(lambda t: frame(i, t), DUR[i], P('v_%d.mp4' % (i + 1)))
