# -*- coding: utf-8 -*-
"""땅따먹기 하이라이트: 표지 4개 + 스토리 9장"""
import os, math
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1080 * S, 1920 * S
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'highlights2')
os.makedirs(OUT, exist_ok=True)

PAPER = '#eef1ec'; INK = '#17201b'; MUTED = '#5d6a62'; LINE = '#cfd6cf'
EMPTY = '#e2e7e1'; ACCENT = '#e2531b'; WHITE = '#ffffff'
BLUE = '#1735cc'; GREEN = '#42ea50'; PINK = '#e62285'; PURPLE = '#716de2'
TEAL = '#3cc696'; LIME = '#d0ec60'; CYAN = '#20e4dc'

NOTO = '/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'


def J(size):
    return ImageFont.truetype(os.path.join(HERE, 'Jua.ttf'), int(size * S))


def N(size, weight='Bold'):
    return ImageFont.truetype(NOTO % weight, int(size * S), index=1)  # index 1 = KR


def p(v):
    return int(round(v * S))


class Card:
    def __init__(self, w=W, h=H, bg=PAPER):
        self.im = Image.new('RGB', (w, h), bg)
        self.d = ImageDraw.Draw(self.im)

    def text(self, xy, s, font, fill=INK, anchor='mm'):
        if '·' in s and font.path.endswith('Jua.ttf'):
            parts = [t.strip() for t in s.split('·')]
            gap = font.size * 0.62
            ws = [self.d.textlength(t, font=font) for t in parts]
            total = sum(ws) + gap * (len(parts) - 1)
            x = p(xy[0]) - (total / 2 if anchor[0] == 'm' else (total if anchor[0] == 'r' else 0))
            y = p(xy[1])
            for i, t in enumerate(parts):
                self.d.text((x, y), t, font=font, fill=fill, anchor='l' + anchor[1])
                x += ws[i]
                if i < len(parts) - 1:
                    r = font.size * 0.075
                    cx = x + gap / 2
                    self.d.ellipse((cx - r, y - r, cx + r, y + r), fill=fill)
                    x += gap
            return
        self.d.text((p(xy[0]), p(xy[1])), s, font=font, fill=fill, anchor=anchor)

    def width(self, s, font):
        if '·' in s and font.path.endswith('Jua.ttf'):
            parts = [t.strip() for t in s.split('·')]
            return (sum(self.d.textlength(t, font=font) for t in parts) + font.size * 0.62 * (len(parts) - 1)) / S
        return self.d.textlength(s, font=font) / S

    def rrect(self, box, r, fill=None, outline=None, width=0):
        x0, y0, x1, y1 = box
        self.d.rounded_rectangle((p(x0), p(y0), p(x1), p(y1)), p(r), fill=fill, outline=outline, width=p(width))

    def rect(self, box, fill=None, outline=None, width=0):
        x0, y0, x1, y1 = box
        self.d.rectangle((p(x0), p(y0), p(x1), p(y1)), fill=fill, outline=outline, width=p(width))

    def circle(self, c, r, fill=None, outline=None, width=0):
        self.d.ellipse((p(c[0] - r), p(c[1] - r), p(c[0] + r), p(c[1] + r)), fill=fill, outline=outline, width=p(width))

    def poly(self, pts, fill):
        self.d.polygon([(p(x), p(y)) for x, y in pts], fill=fill)

    def line(self, pts, fill, width):
        self.d.line([(p(x), p(y)) for x, y in pts], fill=fill, width=p(width), joint='curve')

    def arrow(self, a, b, fill=INK, width=14, head=44, cap=True):
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        bx = b[0] - math.cos(ang) * head * 0.8
        by = b[1] - math.sin(ang) * head * 0.8
        self.line([a, (bx, by)], fill, width)
        if cap:
            self.circle(a, width / 2, fill=fill)
        l = (b[0] - math.cos(ang - 0.5) * head * 1.25, b[1] - math.sin(ang - 0.5) * head * 1.25)
        r = (b[0] - math.cos(ang + 0.5) * head * 1.25, b[1] - math.sin(ang + 0.5) * head * 1.25)
        self.poly([b, l, r], fill)

    def save(self, name, size):
        path = os.path.join(OUT, name)
        self.im.resize(size, Image.LANCZOS).save(path, optimize=True)
        return path


# ---------- 스토리 공통 틀 ----------
def story(tag_ko, tag_en, idx, total, title, title_en, title_size=112):
    c = Card()
    # 위쪽 꼬리표
    label = '%s · %s' % (tag_ko, tag_en)
    f = J(44)
    tw = c.width(label, f)
    x0 = 540 - (tw + 88) / 2
    c.rrect((x0, 268, x0 + tw + 88, 268 + 84), 42, fill=ACCENT)
    c.text((540, 268 + 43), label, f, fill=WHITE)
    # 쪽 표시 점
    if total > 1:
        gap = 34
        sx = 540 - gap * (total - 1) / 2
        for i in range(total):
            c.circle((sx + gap * i, 392), 9, fill=INK if i == idx else LINE)
    # 제목
    c.text((540, 510), title, J(title_size), fill=INK)
    c.text((540, 614), title_en, N(44, 'Bold'), fill=MUTED)
    return c


def body(c, y, lines, gap=140):
    """lines: [(한글, 영어)] 한글은 Jua, 영어는 Noto"""
    for ko, en in lines:
        c.text((540, y), ko, J(58), fill=INK)
        c.text((540, y + 54), en, N(32, 'Medium'), fill=MUTED)
        y += gap
    return y


def footer(c):
    c.text((540, 1640), '@ddang.game', J(38), fill='#a9b3ab')


def panel(c, box):
    x0, y0, x1, y1 = box
    c.rrect((x0, y0, x1, y1), 36, fill=WHITE, outline=LINE, width=3)


def grid(c, x, y, cols, rows, cell, colors=None, line=WHITE):
    """colors: {(col,row): color}"""
    colors = colors or {}
    for r in range(rows):
        for q in range(cols):
            fill = colors.get((q, r), EMPTY)
            c.rect((x + q * cell, y + r * cell, x + (q + 1) * cell, y + (r + 1) * cell), fill=fill)
    for q in range(cols + 1):
        c.rect((x + q * cell - 2, y - 2, x + q * cell + 2, y + rows * cell + 2), fill=line)
    for r in range(rows + 1):
        c.rect((x - 2, y + r * cell - 2, x + cols * cell + 2, y + r * cell + 2), fill=line)


def bubble(c, cx, y, who, msg, w=560):
    """댓글 모양"""
    x0 = cx - w / 2
    c.rrect((x0, y, x0 + w, y + 132), 30, fill=WHITE, outline=LINE, width=3)
    c.circle((x0 + 70, y + 66), 36, fill=LINE)
    c.text((x0 + 128, y + 42), who, N(30, 'Medium'), fill=MUTED, anchor='lm')
    c.text((x0 + 128, y + 90), msg, J(52), fill=INK, anchor='lm')


def lighten(hexc, t=0.55):
    h = hexc.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % tuple(int(v + (255 - v) * t) for v in (r, g, b))


# ---------- 참가 ----------
def join1():
    c = story('참가', 'Join', 0, 7, '댓글에 숫자 하나!', 'Comment one number')
    bubble(c, 540, 686, '@참가자1', '34', w=420)
    panel(c, (160, 846, 920, 1226))
    gx, gy, cell = 336, 946, 44
    cols, rows = 12, 6
    tq, tr = 7, 3
    cm = {(tq, r): lighten(ACCENT, 0.72) for r in range(rows)}
    cm[(tq, tr)] = ACCENT
    grid(c, gx, gy, cols, rows, cell, cm)
    cx = gx + tq * cell + cell / 2
    cy = gy + tr * cell + cell / 2
    c.text((cx, gy - 58), '34번 줄', J(36), fill=INK)
    c.poly([(cx, gy - 8), (cx - 14, gy - 30), (cx + 14, gy - 30)], INK)
    c.text((cx + 36, cy), '네 땅!', J(38), fill=ACCENT, anchor='lm')
    body(c, 1300, [
        ('1부터 100까지 아무 숫자나', 'Any number from 1 to 100'),
        ('그 줄 어딘가에 내 땅이 생겨', 'You get a square somewhere in that column'),
    ], gap=128)
    # 링크 스티커 자리
    c.text((540, 1556), '지도는 여기서 · See the map here', J(42), fill=ACCENT)
    c.poly([(540, 1626), (512, 1594), (568, 1594)], ACCENT)
    return c.save('howto_1_join.png', (1080, 1920))

def join2():
    c = story('참가', 'Join', 1, 7, '자리를 고르고 싶으면?', 'Want to pick your spot?', title_size=100)
    bubble(c, 540, 686, '@참가자2', '34, 56', w=420)
    panel(c, (190, 846, 890, 1206))
    gx, gy, cell = 264, 866, 46
    cols, rows = 12, 7
    cols_map = {}
    for q in range(4, 8):
        for r in range(2, 5):
            cols_map[(q, r)] = BLUE
    cols_map[(8, 3)] = ACCENT
    grid(c, gx, gy, cols, rows, cell, cols_map)
    a = (gx + 6 * cell + cell / 2, gy + 3 * cell + cell / 2)
    b = (gx + 8 * cell + cell / 2, gy + 3 * cell + cell / 2)
    c.circle(a, 15, fill=WHITE)
    c.line([(a[0] - 9, a[1] - 9), (a[0] + 9, a[1] + 9)], BLUE, 5)
    c.line([(a[0] - 9, a[1] + 9), (a[0] + 9, a[1] - 9)], BLUE, 5)
    c.arrow((a[0] + 22, a[1] - 46), (b[0], b[1] - 30), fill=INK, width=7, head=22)
    c.text((b[0] + 36, b[1]), '여기!', J(38), fill=ACCENT, anchor='lm')
    body(c, 1282, [
        ('숫자 두 개를 적어. 가로, 세로', 'Two numbers: across, then down'),
        ('주인이 있으면 가장 가까운 빈칸', 'Taken? You get the nearest empty square'),
        ('넓히는 건 다음 날부터', 'Expanding starts the next day'),
    ], gap=124)
    footer(c)
    return c.save('howto_2_join.png', (1080, 1920))


# ---------- 규칙 ----------
def rules1():
    c = story('규칙', 'Rules', 2, 7, '매일 방향이 하나 나와', 'One direction every day')
    cx, cy = 540, 960
    c.rrect((cx - 90, cy - 90, cx + 90, cy + 90), 26, fill=BLUE)
    c.text((cx, cy), '내 땅', J(44), fill=WHITE)
    dirs = [((0, -1), '위', 'Up'), ((0, 1), '아래', 'Down'), ((-1, 0), '왼쪽', 'Left'), ((1, 0), '오른쪽', 'Right')]
    for (dx, dy), ko, en in dirs:
        on = (dx, dy) == (1, 0)
        col = ACCENT if on else LINE
        a = (cx + dx * 118, cy + dy * 118)
        b = (cx + dx * (236 if on else 214), cy + dy * 214)
        c.arrow(a, b, fill=col, width=26 if on else 20, head=62 if on else 50)
        tcol = ACCENT if on else '#a9b3ab'
        if dx == 0:
            c.text((cx, cy + dy * 256), '%s · %s' % (ko, en), J(40), fill=tcol)
        else:
            c.text((cx + dx * 330, cy - 22), ko, J(44), fill=tcol)
            c.text((cx + dx * 330, cy + 26), en, J(38), fill=tcol)
    body(c, 1340, [
        ('위, 아래, 왼쪽, 오른쪽 중 하나', 'Up, down, left or right'),
        ('모두 같은 방향으로 넓혀', 'Everyone expands the same way'),
    ])
    footer(c)
    return c.save('howto_3_rules.png', (1080, 1920))

def rules2():
    c = story('규칙', 'Rules', 3, 7, '숫자만큼 땅이 넓어져', 'Your land grows by your number', 104)
    bubble(c, 540, 686, '@참가자1', '4', w=420)
    panel(c, (150, 846, 930, 1262))
    gx, gy, cell = 210, 886, 60
    cm = {}
    for q in range(1, 4):
        for r in range(1, 4):
            cm[(q, r)] = BLUE
    for q in range(4, 8):
        for r in range(1, 4):
            cm[(q, r)] = lighten(BLUE, 0.55)
    grid(c, gx, gy, 11, 4, cell, cm)
    y = gy + 4 * cell + 36
    c.arrow((gx + 4 * cell, y), (gx + 8 * cell, y), fill=ACCENT, width=10, head=30)
    c.text((gx + 6 * cell, y + 50), '4칸 · 4 squares', J(36), fill=ACCENT)
    c.text((gx + 2.5 * cell, gy + 2.5 * cell), '내 땅', J(40), fill=WHITE)
    body(c, 1352, [
        ('댓글에 1부터 10까지 숫자 하나', 'Comment one number, 1 to 10'),
        ('그쪽 가장자리 전체가 그만큼 나아가', 'That whole side moves forward that far'),
    ])
    footer(c)
    return c.save('howto_4_rules.png', (1080, 1920))

def rules3():
    c = story('규칙', 'Rules', 4, 7, '겹치면 작은 땅이 따먹어', 'Overlap? The smaller land takes it', 98)
    panel(c, (130, 690, 950, 1140))
    gx, gy, cell = 180, 796, 60
    cm = {}
    for q in range(5, 11):
        for r in range(0, 5):
            cm[(q, r)] = BLUE
    cm[(1, 2)] = ACCENT
    cm[(2, 2)] = ACCENT
    for q in range(3, 5):
        cm[(q, 2)] = lighten(ACCENT, 0.5)
    for q in range(5, 7):
        cm[(q, 2)] = ACCENT
    grid(c, gx, gy, 12, 5, cell, cm)
    c.text((gx + 2.4 * cell, gy + 1.5 * cell - 2), '작은 땅 · Small', J(36), fill=ACCENT)
    c.text((gx + 8 * cell, gy - 40), '큰 땅 · Big', J(38), fill=BLUE)
    c.arrow((gx + 3 * cell, gy + 2.5 * cell), (gx + 7 * cell - 8, gy + 2.5 * cell), fill=WHITE, width=9, head=28)
    c.rrect((gx + 5 * cell + 6, gy + 3 * cell + 8, gx + 7 * cell + 54, gy + 4 * cell - 6), 10, fill=BLUE)
    c.text((gx + 6.4 * cell, gy + 3.5 * cell), '따먹음!', J(38), fill=WHITE)
    body(c, 1232, [
        ('한 칸짜리가 1등 땅도 따먹어', 'A single square can take from No.1'),
        ('크기는 넓히기 전 기준', 'Sizes are compared before expanding'),
        ('크기가 같으면 먼저 댓글 단 사람', 'Same size? The earlier comment takes it'),
    ])
    footer(c)
    return c.save('howto_5_rules.png', (1080, 1920))

def rules4():
    c = story('규칙', 'Rules', 5, 7, '땅이 갈라지면?', 'Land split in two?')
    panel(c, (180, 700, 900, 1036))
    gx, gy, cell = 254, 738, 52
    cm = {}
    for q in range(1, 10):
        for r in range(1, 5):
            cm[(q, r)] = BLUE if q < 6 else lighten(ACCENT, 0.45)
    for r in range(0, 5):
        cm[(6, r)] = ACCENT
    grid(c, gx, gy, 11, 5, cell, cm)
    c.text((gx + 3.5 * cell, gy + 3 * cell), '내 땅', J(56), fill=WHITE)
    c.text((gx + 8.5 * cell, gy + 3 * cell), '넘어감', J(40), fill=INK)
    body(c, 1150, [
        ('가장 큰 조각이 내 땅으로 남아', 'You keep the biggest piece'),
        ('나머지는 가른 사람이 가져가', 'The rest goes to whoever cut it'),
        ('따로 할 건 없어. 자동이야', 'Nothing to do. It happens automatically'),
    ], gap=140)
    footer(c)
    return c.save('howto_6_rules.png', (1080, 1920))

# ---------- 시간 ----------
def time1():
    c = story('시간', 'Time', 6, 7, '매일 저녁 8시', 'Every day at 8 PM (KST)')
    panel(c, (110, 700, 970, 1150))
    x0, xm, x1, y = 220, 690, 860, 876
    c.line([(x0, y), (x1, y)], LINE, 14)
    c.line([(x0, y), (xm, y)], ACCENT, 14)
    c.circle((x0, y), 28, fill=INK)
    c.circle((xm, y), 28, fill=ACCENT)
    c.circle((x1, y), 28, fill=INK)
    c.text((x0 - 34, y - 86), '저녁 8시', J(48), fill=INK, anchor='lm')
    c.text((xm - 10, y - 86), '다음 날 6시', J(48), fill=ACCENT)
    c.text((x1 + 10, y - 86), '8시', J(48), fill=INK)
    c.text((x0 - 34, y + 72), '결과 영상', J(38), fill=INK, anchor='lm')
    c.text((x0 - 34, y + 116), 'Results', N(28, 'Medium'), fill=MUTED, anchor='lm')
    c.text((xm - 10, y + 72), '마감', J(38), fill=ACCENT)
    c.text((xm - 10, y + 116), 'Closes', N(28, 'Medium'), fill=MUTED)
    c.text((x1 + 10, y + 72), '결과', J(38), fill=INK)
    c.text((x1 + 10, y + 116), 'Results', N(28, 'Medium'), fill=MUTED)
    label = '이 사이에 댓글 · Comment in between'
    f = J(34)
    tw = c.width(label, f)
    cxm = 540
    c.rrect((cxm - tw / 2 - 40, y + 172, cxm + tw / 2 + 40, y + 244), 36, fill=ACCENT)
    c.text((cxm, y + 209), label, f, fill=WHITE)
    c.arrow((455, y + 170), (455, y + 30), fill=ACCENT, width=7, head=22)
    body(c, 1240, [
        ('결과는 매일 저녁 8시', 'Results every day at 8 PM KST'),
        ('참여는 다음 날 저녁 6시까지', 'Comment until 6 PM KST the next day'),
        ('3일 연속 쉬면 그다음부터 땅을 못 지켜', 'Miss 3 days in a row and your land can’t defend'),
    ])
    footer(c)
    return c.save('howto_7_time.png', (1080, 1920))

# ---------- 패치 ----------
def medal(c, cx, cy, color, kind):
    # 리본
    c.poly([(cx - 46, cy + 50), (cx - 70, cy + 150), (cx - 30, cy + 124), (cx - 8, cy + 156), (cx + 4, cy + 60)], lighten(color, 0.35))
    c.poly([(cx + 46, cy + 50), (cx + 70, cy + 150), (cx + 30, cy + 124), (cx + 8, cy + 156), (cx - 4, cy + 60)], lighten(color, 0.35))
    c.circle((cx, cy), 92, fill=color)
    c.circle((cx, cy), 74, outline=WHITE, width=5)
    if kind == '100':
        c.text((cx, cy + 2), '100', J(62), fill=WHITE)
    elif kind == '7':
        c.text((cx, cy + 2), '7', J(92), fill=WHITE)
    elif kind == 'flag':
        c.rrect((cx - 30, cy - 46, cx - 20, cy + 48), 5, fill=WHITE)
        c.poly([(cx - 20, cy - 44), (cx + 40, cy - 22), (cx - 20, cy + 2)], WHITE)
    elif kind == 'crown':
        c.poly([(cx - 46, cy + 30), (cx - 52, cy - 30), (cx - 22, cy - 2), (cx, cy - 44),
                (cx + 22, cy - 2), (cx + 52, cy - 30), (cx + 46, cy + 30)], WHITE)
        c.line([(cx - 40, cy + 44), (cx + 40, cy - 48)], color, 16)
        c.line([(cx - 40, cy + 44), (cx + 40, cy - 48)], WHITE, 6)
    elif kind == 'cut':
        c.rrect((cx - 50, cy - 30, cx - 10, cy + 30), 8, fill=WHITE)
        c.rrect((cx + 10, cy - 30, cx + 50, cy + 30), 8, fill=WHITE)
    elif kind == '?':
        c.text((cx, cy + 2), '?', J(96), fill=WHITE)


def badge_rows(c, rows, y0=730, gap=290):
    y = y0
    for color, kind, ko, en, dko, den in rows:
        c.rrect((110, y - 120, 970, y + 130), 40, fill=WHITE, outline=LINE, width=3)
        medal(c, 250, y - 22, color, kind)
        c.text((390, y - 62), ko, J(64), fill=INK, anchor='lm')
        c.text((390 + c.width(ko, J(64)) + 22, y - 56), en, N(32, 'Bold'), fill=MUTED, anchor='lm')
        c.text((390, y + 12), dko, J(42), fill=INK, anchor='lm')
        c.text((390, y + 66), den, N(30, 'Medium'), fill=MUTED, anchor='lm')
        y += gap


def badges1():
    c = story('패치', 'Badges', 0, 2, '패치를 모아봐', 'Collect badges')
    badge_rows(c, [
        (ACCENT, '100', '지주', 'Landlord', '땅 100칸마다 하나', 'One for every 100 squares'),
        (BLUE, '7', '개근', 'Streak', '7 · 30 · 100일 연속 참가', '7 · 30 · 100 days in a row'),
        (TEAL, 'flag', '개척자', 'Pioneer', '첫날 참가한 사람', 'Joined on day one'),
    ], y0=800)
    footer(c)
    return c.save('badges_1.png', (1080, 1920))


def badges2():
    c = story('패치', 'Badges', 1, 2, '이런 패치도 있어', 'More badges')
    badge_rows(c, [
        (PINK, 'crown', '자이언트 킬러', 'Giant Killer', '그날 1등의 땅을 따먹음', 'Took land from the day’s No.1'),
        (PURPLE, 'cut', '허리 끊기', 'Cutter', '남의 땅을 두 조각으로 가름', 'Split someone’s land in two'),
        (INK, '?', '숨은 패치', 'Hidden', '찾아낸 사람만 알 수 있어', 'Only finders know'),
    ], y0=800)
    footer(c)
    return c.save('badges_2.png', (1080, 1920))


# ---------- 표지 ----------
def cover(name, kind):
    c = Card(1080 * S, 1080 * S, ACCENT)
    cx, cy = 540, 540
    if kind == 'join':   # 위치 핀
        c.circle((cx, cy - 50), 150, fill=WHITE)
        c.poly([(cx - 120, cy + 40), (cx + 120, cy + 40), (cx, cy + 230)], WHITE)
        c.circle((cx, cy - 50), 62, fill=ACCENT)
    elif kind == 'rules':  # 네 방향 화살표
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            c.arrow((cx + dx * 60, cy + dy * 60), (cx + dx * 250, cy + dy * 250), fill=WHITE, width=52, head=96, cap=False)
        c.rrect((cx - 78, cy - 78, cx + 78, cy + 78), 22, fill=WHITE)
        c.rrect((cx - 44, cy - 44, cx + 44, cy + 44), 12, fill=ACCENT)
    elif kind == 'time':  # 시계
        c.circle((cx, cy), 200, fill=WHITE)
        c.circle((cx, cy), 158, fill=ACCENT)
        c.line([(cx, cy), (cx, cy - 104)], WHITE, 30)
        c.line([(cx, cy), (cx - 80, cy + 48)], WHITE, 30)
        c.circle((cx, cy - 104), 15, fill=WHITE)
        c.circle((cx - 80, cy + 48), 15, fill=WHITE)
        c.circle((cx, cy), 24, fill=WHITE)
    elif kind == 'badges':  # 메달
        c.poly([(cx - 96, cy + 40), (cx - 140, cy + 236), (cx - 62, cy + 186), (cx - 14, cy + 250), (cx + 10, cy + 60)], '#ffd9c8')
        c.poly([(cx + 96, cy + 40), (cx + 140, cy + 236), (cx + 62, cy + 186), (cx + 14, cy + 250), (cx - 10, cy + 60)], '#ffd9c8')
        c.circle((cx, cy - 50), 180, fill=WHITE)
        c.circle((cx, cy - 50), 136, fill=ACCENT)
        # 별
        pts = []
        for i in range(10):
            r = 96 if i % 2 == 0 else 42
            a = -math.pi / 2 + i * math.pi / 5
            pts.append((cx + r * math.cos(a), cy - 50 + r * math.sin(a)))
        c.poly(pts, WHITE)
    elif kind == 'winners':  # 트로피
        top = cy - 230
        # 손잡이
        c.circle((cx - 170, top + 110), 96, fill='#ffd9c8')
        c.circle((cx + 170, top + 110), 96, fill='#ffd9c8')
        c.circle((cx - 170, top + 110), 52, fill=ACCENT)
        c.circle((cx + 170, top + 110), 52, fill=ACCENT)
        # 컵
        c.rect((cx - 170, top, cx + 170, top + 150), fill=WHITE)
        c.circle((cx, top + 150), 170, fill=WHITE)
        c.rect((cx - 300, top - 200, cx + 300, top), fill=ACCENT)
        c.rrect((cx - 190, top - 16, cx + 190, top + 30), 20, fill=WHITE)
        # 기둥과 받침
        c.rect((cx - 34, top + 300, cx + 34, top + 400), fill=WHITE)
        c.rrect((cx - 150, top + 390, cx + 150, top + 460), 22, fill=WHITE)
        # 별
        pts = []
        for i in range(10):
            r = 84 if i % 2 == 0 else 36
            a = -math.pi / 2 + i * math.pi / 5
            pts.append((cx + r * math.cos(a), top + 150 + r * math.sin(a)))
        c.poly(pts, ACCENT)
    elif kind == 'results':  # 시상대(1·2·3등) — 결과 모음
        base = cy + 190
        w = 150; g = 14
        hs = [(-1, 210, '2'), (0, 330, '1'), (1, 140, '3')]
        for k, h, n in hs:
            x0 = cx + k * (w + g) - w / 2
            c.rrect((x0, base - h, x0 + w, base), 20, fill=WHITE if k == 0 else '#ffd9c8')
            c.rect((x0, base - 30, x0 + w, base), fill=WHITE if k == 0 else '#ffd9c8')
            c.text((x0 + w / 2, base - h + 78), n, J(110), fill=ACCENT)
        c.rrect((cx - 1.5 * w - g - 30, base, cx + 1.5 * w + g + 30, base + 34), 17, fill=WHITE)
        # 1등 위 별
        pts = []
        top = base - 330 - 80
        for i in range(10):
            r = 62 if i % 2 == 0 else 27
            a = -math.pi / 2 + i * math.pi / 5
            pts.append((cx + r * math.cos(a), top + r * math.sin(a)))
        c.poly(pts, WHITE)
    elif kind == 'results_map':  # 땅이 나뉜 판
        x0, y0, n, u = cx - 230, cy - 230, 4, 115
        c.rrect((x0 - 26, y0 - 26, x0 + n * u + 26, y0 + n * u + 26), 44, fill=WHITE)
        PEACH = '#ffd9c8'; DEEP = '#b83d10'
        lay = ['AABB', 'AABC', 'DDCC', 'D.CC']
        colm = {'A': ACCENT, 'B': PEACH, 'C': DEEP, 'D': '#f39a6f', '.': WHITE}
        for r_, row in enumerate(lay):
            for q, ch in enumerate(row):
                c.rect((x0 + q * u + 5, y0 + r_ * u + 5, x0 + (q + 1) * u - 5, y0 + (r_ + 1) * u - 5), fill=colm[ch])
    elif kind == 'results_cal':  # 달력(날마다의 결과)
        x0, y0, x1, y1 = cx - 230, cy - 200, cx + 230, cy + 240
        c.rrect((x0, y0, x1, y1), 44, fill=WHITE)
        c.rrect((x0, y0, x1, y0 + 120), 44, fill='#ffd9c8')
        c.rect((x0, y0 + 70, x1, y0 + 120), fill='#ffd9c8')
        for dx in (-120, 120):
            c.rrect((cx + dx - 20, y0 - 50, cx + dx + 20, y0 + 50), 20, fill=WHITE)
        k = 0
        for r_ in range(3):
            for q in range(4):
                px, py = x0 + 62 + q * 112, y0 + 180 + r_ * 96
                hot = (r_, q) == (1, 2)
                c.rrect((px - 36, py - 36, px + 36, py + 36), 16, fill=ACCENT if hot else '#ffd9c8')
                k += 1
    elif kind == 'results_flag':  # 땅에 꽂은 깃발
        c.circle((cx, cy + 330), 330, fill=WHITE)
        c.rect((0, cy + 250, 1080, 1080), fill=ACCENT)
        c.rrect((cx - 300, cy + 200, cx + 300, cy + 250), 25, fill=WHITE)
        c.rrect((cx - 70, cy - 290, cx - 38, cy + 60), 16, fill=WHITE)
        c.poly([(cx - 38, cy - 280), (cx + 210, cy - 200), (cx - 38, cy - 110)], WHITE)
        c.circle((cx - 54, cy - 300), 30, fill='#ffd9c8')
    return c.save(name, (1080, 1080))


if __name__ == '__main__':
    out = [cover('cover_1_howto.png', 'rules'), cover('cover_2_badges.png', 'badges'),
           join1(), join2(), rules1(), rules2(), rules3(), rules4(), time1(), badges1(), badges2()]
    for o in out:
        print(o)
