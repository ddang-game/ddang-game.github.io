# -*- coding: utf-8 -*-
"""일차 표지: python3 day_cover.py <일차> <방향 U/D/L/R>"""
import sys, os, math
import highlights as H
from highlights import Card, J, N, INK, MUTED, LINE, WHITE, ACCENT, PAPER, EMPTY
HERE = os.path.dirname(os.path.abspath(__file__))
DIRS = {'U': ('위쪽', 'UP', 0, -1), 'D': ('아래쪽', 'DOWN', 0, 1), 'L': ('왼쪽', 'LEFT', -1, 0), 'R': ('오른쪽', 'RIGHT', 1, 0)}

def big_arrow(c, cx, cy, dx, dy, L, col):
    hw, hl, th = L * 0.36, L * 0.42, L * 0.2
    ax, ay = cx - dx * L / 2, cy - dy * L / 2
    bx, by = cx + dx * L / 2, cy + dy * L / 2
    mx, my = bx - dx * hl, by - dy * hl
    px, py = -dy, dx
    c.poly([(ax + px * th / 2, ay + py * th / 2), (mx + px * th / 2, my + py * th / 2), (mx + px * hw, my + py * hw), (bx, by),
            (mx - px * hw, my - py * hw), (mx - px * th / 2, my - py * th / 2), (ax - px * th / 2, ay - py * th / 2)], col)
    c.circle((ax, ay), th / 2, fill=col)

def cover(day, d):
    ko, en, dx, dy = DIRS[d]
    H.OUT = os.path.join(HERE, 'covers'); os.makedirs(H.OUT, exist_ok=True)
    c = Card()
    # 바탕 모눈
    for i in range(0, 1081, 90):
        c.rect((i - 1, 0, i + 1, 1920), fill='#e4e9e3')
    for j in range(0, 1921, 90):
        c.rect((0, j - 1, 1080, j + 1), fill='#e4e9e3')
    label = '%d일차 · Day %d' % (day, day)
    f = J(64); tw = c.width(label, f)
    c.text((540, 440), '땅따먹기 · Land Grab', J(56), fill=MUTED)
    c.rrect((540 - tw / 2 - 56, 530, 540 + tw / 2 + 56, 650), 60, fill=INK)
    c.text((540, 591), label, f, fill=WHITE)
    c.text((540, 770), '오늘은', J(120), fill=INK)
    c.text((540, 930), ko + '!', J(200), fill=ACCENT)
    L, ay = (320, 1196) if dy else (400, 1200)
    big_arrow(c, 552, ay + 12, dx, dy, L, '#cfd6cf')
    big_arrow(c, 540, ay, dx, dy, L, ACCENT)
    c.text((540, 1450), "Today: %s" % en, J(72), fill=INK)
    c.text((540, 1538), '처음이면 댓글에 숫자 하나, 1부터 100까지', J(46), fill=MUTED)
    c.text((540, 1602), 'New here? Comment one number, 1 to 100', N(34, 'Bold'), fill=MUTED)
    return c.save('ddang_day%d_cover.png' % day, (1080, 1920))

if __name__ == '__main__':
    print(cover(int(sys.argv[1]), sys.argv[2]))
