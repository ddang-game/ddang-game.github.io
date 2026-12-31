# -*- coding: utf-8 -*-
"""새해 스토리: 땅따먹기 판(모눈) 위에 칸으로 그린 2027과 불꽃. python3 newyear.py"""
import os, sys, random, math
sys.path.insert(0, '/home/claude/ddang-game.github.io')
import highlights as H
from highlights import Card, J, N, INK, MUTED, LINE, WHITE, ACCENT, PAPER
PAL = ['#e2531b', '#2a7de1', '#d65db1', '#f0b400', '#7b4fd6', '#18a999', '#e84a5f', '#3fb950']
random.seed(2027)
G = 33
X0, Y0, SZ = 60, 590, 960
u = SZ / G
EMPTY = '#e2e7e1'
cells = {}
DIG = {'2': ['111', '001', '111', '100', '111'], '0': ['111', '101', '101', '101', '111'], '7': ['111', '001', '001', '010', '010']}
# 2027: 글자마다 땅 색 하나, 한 획이 두 칸
txt = '2027'; cols = [PAL[0], PAL[1], PAL[3], PAL[4]]
DW = 6; GAP = 2
tot = len(txt) * DW + (len(txt) - 1) * GAP
x0 = (G - tot) // 2 + 1; y0 = 17
for i, ch in enumerate(txt):
    for r, line in enumerate(DIG[ch]):
        for q, v in enumerate(line):
            if v == '1':
                for dx in (0, 1):
                    for dy in (0, 1): cells[(x0 + i * (DW + GAP) + q * 2 + dx, y0 + r * 2 + dy)] = cols[i]
# 불꽃 세 개
def burst(cx, cy, R, col, col2):
    cells[(cx, cy)] = '#ffffff'
    for k in range(8):
        a = k * math.pi / 4
        for r in range(2, R + 1):
            x = int(round(cx + r * math.cos(a))); y = int(round(cy + r * math.sin(a)))
            if 0 <= x < G and 0 <= y < 16: cells[(x, y)] = col if r < R else col2
burst(7, 7, 5, PAL[2], PAL[3])
burst(16, 5, 4, PAL[5], PAL[1])
burst(25, 8, 5, PAL[6], PAL[3])
# 아래쪽 색종이
free = [(x, y) for x in range(G) for y in range(29, G) if (x, y) not in cells]
for k in random.sample(free, 40): cells[k] = random.choice(PAL)
free = [(x, y) for x in range(G) for y in range(0, 16) if (x, y) not in cells]
for k in random.sample(free, 18): cells[k] = '#ffffff'

c = Card()
c.text((540, 380), '해피 뉴 이어!', J(104), fill=INK)
c.text((540, 482), 'Happy New Year from @ddang.game', N(40, 'Bold'), fill=MUTED)
c.rrect((X0 - 18, Y0 - 18, X0 + SZ + 18, Y0 + SZ + 18), 36, fill=WHITE, outline=LINE, width=4)
for y in range(G):
    for x in range(G):
        col = cells.get((x, y), EMPTY)
        c.rect((X0 + x * u + 1.2, Y0 + y * u + 1.2, X0 + (x + 1) * u - 1.2, Y0 + (y + 1) * u - 1.2), fill=col)
H.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'posts')
os.makedirs(H.OUT, exist_ok=True)
print(c.save('ddang_newyear_story.png', (1080, 1920)))
