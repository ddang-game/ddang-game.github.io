# -*- coding: utf-8 -*-
"""크리스마스 스토리: 땅따먹기 판(모눈) 위에 칸으로 그린 트리. python3 xmas.py"""
import os, sys, random
sys.path.insert(0, '/home/claude/ddang-game.github.io')
import highlights as H
from highlights import Card, J, N, INK, MUTED, LINE, WHITE, ACCENT, PAPER
try:
    import colors as C
    PAL = [C.color_of(i) if hasattr(C, 'color_of') else None for i in range(30)]
    PAL = [c for c in PAL if c]
except Exception:
    PAL = []
if not PAL: PAL = ['#e2531b', '#2a7de1', '#d65db1', '#f0b400', '#7b4fd6', '#18a999', '#e84a5f', '#3fb950']
random.seed(1225)
G = 33                      # 판 한 변 칸 수
X0, Y0, SZ = 78, 470, 924   # 판 위치와 크기
u = SZ / G
EMPTY = '#e2e7e1'; GREEN = ['#2f9e44', '#37b24d', '#2b8a3e']; TRUNK = '#8a4b2a'; STAR = '#f6c400'; SNOW = '#ffffff'
cells = {}
cx = G // 2
# 별
for dx, dy in [(0, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (-2, 1), (2, 1)]: cells[(cx + dx, 2 + dy)] = STAR
# 세 단 트리
row = 4
tiers = [(1, 5), (3, 8), (5, 11)]   # (맨 윗줄 반너비, 맨 아랫줄 반너비)
for a, b in tiers:
    for w in range(a, b + 1):
        for x in range(cx - w, cx + w + 1): cells[(x, row)] = GREEN[(x + row) % 3]
        row += 1
tree = [k for k, v in cells.items() if v in GREEN]
# 장식: 참가자 땅 색
inner = [k for k in tree if all((k[0] + dx, k[1]) in cells for dx in (-1, 1))]
orn = []
for k in sorted(inner, key=lambda k: random.random()):
    if all(abs(k[0] - o[0]) + abs(k[1] - o[1]) >= 4 for o in orn): orn.append(k)
for i, k in enumerate(orn):
    col = PAL[i % len(PAL)]
    cells[k] = col if isinstance(col, str) else '#%02x%02x%02x' % tuple(col[:3])
# 줄기와 땅
for y in range(row, row + 3):
    for x in range(cx - 1, cx + 2): cells[(x, y)] = TRUNK
base = row + 3
for x in range(3, G - 3): cells[(x, base)] = SNOW
for x in range(5, G - 5): cells[(x, base + 1)] = SNOW
# 눈
free = [(x, y) for x in range(G) for y in range(G) if (x, y) not in cells and y < base]
for k in random.sample(free, 46): cells[k] = SNOW

c = Card()
label = '메리 크리스마스!'
f = J(96)
c.text((540, 270), label, f, fill=INK)
c.text((540, 360), 'Merry Christmas from Land Grab', N(40, 'Bold'), fill=MUTED)
c.rrect((X0 - 18, Y0 - 18, X0 + SZ + 18, Y0 + SZ + 18), 36, fill=WHITE, outline=LINE, width=4)
for y in range(G):
    for x in range(G):
        col = cells.get((x, y), EMPTY)
        c.rect((X0 + x * u + 1.2, Y0 + y * u + 1.2, X0 + (x + 1) * u - 1.2, Y0 + (y + 1) * u - 1.2), fill=col)
tw = c.width('오늘도 땅따먹기 할 사람?', J(60))
c.rrect((540 - tw / 2 - 50, 1500, 540 + tw / 2 + 50, 1604), 52, fill=ACCENT)
c.text((540, 1552), '오늘도 땅따먹기 할 사람?', J(60), fill=WHITE)
c.text((540, 1660), '댓글에 숫자 하나면 네 땅이 생겨', N(32, 'Medium'), fill=MUTED)
c.text((540, 1704), 'Comment one number to get your land', N(28, 'Medium'), fill=MUTED)
c.text((540, 1772), '@ddang.game', N(36, 'Bold'), fill=INK)
H.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'posts')
os.makedirs(H.OUT, exist_ok=True)
print(c.save('ddang_xmas_story.png', (1080, 1920)))
