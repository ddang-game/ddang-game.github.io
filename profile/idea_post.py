# -*- coding: utf-8 -*-
"""아이디어 모집 게시글 (1080x1350)"""
import os
import highlights as H
from highlights import Card, J, N, INK, MUTED, WHITE, ACCENT
HERE = os.path.dirname(os.path.abspath(__file__))
c = Card(2160, 2700)
for i in range(0, 1081, 90): c.rect((i - 1, 0, i + 1, 1350), fill='#e4e9e3')
for j in range(0, 1351, 90): c.rect((0, j - 1, 1080, j + 1), fill='#e4e9e3')
c.text((540, 120), '땅따먹기 · Land Grab', J(50), fill=MUTED)
lab = '아이디어 모집 · Ideas wanted'; f = J(54); tw = c.width(lab, f)
c.rrect((540 - tw / 2 - 50, 185, 540 + tw / 2 + 50, 290), 52, fill=INK)
c.text((540, 238), lab, f, fill=WHITE)
c.text((540, 400), '너라면', J(104), fill=INK)
c.text((540, 535), '뭘 추가할래?', J(138), fill=ACCENT)
c.text((540, 640), 'What would you add?', J(54), fill=MUTED)
rows = [('1', '특수 땅', 'Special squares', '밟으면 무슨 일이 생길까?'),
        ('2', '패치', 'Badges', '뭘 해내면 받을까?'),
        ('3', '규칙', 'Rules', '바꾸거나 더하고 싶은 것')]
y = 730
for n, ko, en, sub in rows:
    c.rrect((110, y, 970, y + 138), 34, fill=WHITE, outline='#cfd6cf', width=3)
    c.circle((190, y + 69), 40, fill=ACCENT)
    c.text((190, y + 70), n, J(52), fill=WHITE)
    c.text((262, y + 48), ko, J(58), fill=INK, anchor='lm')
    kw = c.width(ko, J(58))
    c.text((262 + kw + 22, y + 52), en, N(32, 'Bold'), fill=MUTED, anchor='lm')
    c.text((262, y + 102), sub, N(34, 'Medium'), fill=MUTED, anchor='lm')
    y += 158
c.text((540, 1235), '댓글로 알려줘! 채택되면 게임에 들어가', J(46), fill=INK)
c.text((540, 1295), 'Comment your idea. The best ones go in the game', N(30, 'Bold'), fill=MUTED)
os.makedirs(os.path.join(HERE, 'posts'), exist_ok=True)
out = os.path.join(HERE, 'posts', 'ddang_idea_post.png'); from PIL import Image; im = c.im.resize((1080, 1350), Image.LANCZOS); im.save(out); print(out, im.size)
