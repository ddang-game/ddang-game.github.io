# -*- coding: utf-8 -*-
"""픽셀 배지를 쓰는 그림: 하이라이트 패치 2장 + 패치 축하 카드
쓰는 법 (카드):  python3 badge_art.py card <아이디> <패치> [단계] [일차]
  패치: landlord(단계 1~10) streak(단계 7·30·100) pioneer giantkiller cutter conqueror phoenix caver
"""
import os, sys
from PIL import Image
import highlights as H
from highlights import Card, J, N, p, S, INK, MUTED, LINE, WHITE, ACCENT, PAPER

HERE = os.path.dirname(os.path.abspath(__file__))
BADGES = os.path.join(HERE, 'badges')

INFO = {  # 이름(한, 영), 설명(한, 영)
    'landlord': ('지주', 'Landlord', '땅 100칸마다 하나', 'One for every 100 squares'),
    'streak': ('개근', 'Streak', '7 · 30 · 100일 연속 참가', '7 · 30 · 100 days in a row'),
    'pioneer': ('개척자', 'Pioneer', '첫날 참가한 사람', 'Joined on day one'),
    'conqueror': ('정복자', 'Conqueror', '하루에 3명 이상의 땅을 따먹음', 'Took land from 3+ players in a day'),
    'giantkiller': ('자이언트 킬러', 'Giant Killer', '그날 1등의 땅을 따먹음', 'Took land from the day’s No.1'),
    'cutter': ('허리 끊기', 'Splitter', '남의 땅을 두 조각으로 가름', 'Split someone’s land in two'),
    'phoenix': ('불사조', 'Phoenix', '한 칸까지 줄었다가 100칸으로 부활', 'Fell to one square, rose to 100'),
    'caver': ('동굴 탐험가', 'Cave Explorer', '동굴을 처음 지나간 사람', 'First through a cave'),
    'vaultbreaker': ('금고털이', 'Vault Breaker', '금고를 연 사람', 'Opened a vault'),
    'movein': ('재입주', 'Moved Back In', '땅을 다 내주고 다시 들어온 사람', 'Lost it all, then moved back in'),
    'onebite': ('한입만', 'Just One Bite', '남의 땅을 딱 한 칸 따먹음', 'Took exactly one square'),
    'photofinish': ('간발의 차', 'Photo Finish', '겹친 칸을 먼저 단 댓글로 가져감', 'Won an overlap by commenting first'),
    'shortcut': ('지름길', 'Shortcut', '? 칸에서 지름길을 밟음', 'Found a shortcut in a ? square'),
    'prisoner': ('수감자', 'Inmate', '? 칸에서 감옥을 밟음', 'Landed in jail from a ? square'),
    'payback': ('반격 개시', 'Payback', '어제 내 땅을 따먹은 사람의 땅을 따먹음', 'Took land back from yesterday\'s taker'),
    'homecoming': ('본진 탈환', 'Home Reclaimed', '빼앗긴 첫 땅을 되찾음', 'Took back your very first square'),
    'bomb': ('폭탄', 'Bomb', '? 칸에서 폭탄을 밟음', 'Stepped on a bomb in a ? square'),
    'quake': ('지진', 'Earthquake', '? 칸에서 지진을 밟음', 'Set off a quake from a ? square'),
    'idea': ('아이디어', 'Idea', '채택된 아이디어를 낸 사람', 'Suggested an idea that made it into the game'),
    'cleansweep': ('싹쓸이', 'Clean Sweep', '남의 땅을 통째로 따먹은 사람', 'Took a whole land in one day'),
}


def badge_file(key, level=1):
    if key == 'landlord':
        lv = int(level)
        return 'landlord_%d.png' % (lv if lv >= 20 and lv % 10 == 0 else max(1, min(10, lv)))
    if key == 'streak':
        return 'streak_%d.png' % int(level)
    return key + '.png'


def paste_badge(c, name, cx, cy, size):
    """size: 화면 기준 한 변(px). 픽셀이 뭉개지지 않게 정수배로만 키운다."""
    im = Image.open(os.path.join(BADGES, name)).convert('RGBA').resize((64, 64), Image.NEAREST)
    k = max(1, round(size * S / 64))
    im = im.resize((64 * k, 64 * k), Image.NEAREST)
    c.im.paste(im, (int(p(cx) - im.width / 2), int(p(cy) - im.height / 2)), im)


def mystery(c, cx, cy, size):
    """숨은 패치: 물음표 상자"""
    u = size / 16.0
    c.rect((cx - 6 * u, cy - 6 * u, cx + 6 * u, cy + 6 * u), fill=ACCENT)
    c.rect((cx - 5 * u, cy - 5 * u, cx + 5 * u, cy + 5 * u), fill=INK)
    c.rect((cx - 4 * u, cy - 4 * u, cx + 4 * u, cy + 4 * u), fill='#2f3a34')
    q = ['.###.', '#...#', '....#', '...#.', '..#..', '.....', '..#..']
    for r, row in enumerate(q):
        for k, ch in enumerate(row):
            if ch == '#':
                x = cx + (k - 2.5) * u * 0.9
                y = cy + (r - 3.5) * u * 0.9
                c.rect((x, y, x + u * 0.9, y + u * 0.9), fill=ACCENT)


def rows(c, items, y0=770, gap=232):
    y = y0
    for key, level in items:
        c.rrect((90, y - 104, 990, y + 104), 36, fill=WHITE, outline=LINE, width=3)
        if key == 'hidden':
            mystery(c, 200, y, 176)
            ko, en, dko, den = '숨은 패치', 'Hidden', '찾아낸 사람만 알 수 있어', 'Only finders know'
        else:
            paste_badge(c, badge_file(key, level), 200, y, 176)
            ko, en, dko, den = INFO[key]
        f = J(60)
        c.text((322, y - 50), ko, f, fill=INK, anchor='lm')
        c.text((322 + c.width(ko, f) + 20, y - 44), en, N(30, 'Bold'), fill=MUTED, anchor='lm')
        c.text((322, y + 14), dko, J(40), fill=INK, anchor='lm')
        c.text((322, y + 62), den, N(28, 'Medium'), fill=MUTED, anchor='lm')
        y += gap


def highlight_pages(out):
    H.OUT = out
    os.makedirs(out, exist_ok=True)
    c = H.story('패치', 'Badges', 0, 2, '패치를 모아봐', 'Collect badges')
    rows(c, [('landlord', 1), ('streak', 7), ('pioneer', 1), ('conqueror', 1)])
    H.footer(c)
    a = c.save('badges_1.png', (1080, 1920))
    c = H.story('패치', 'Badges', 1, 2, '이런 패치도 있어', 'More badges')
    rows(c, [('giantkiller', 1), ('cutter', 1), ('phoenix', 1), ('hidden', 1)])
    H.footer(c)
    b = c.save('badges_2.png', (1080, 1920))
    return [a, b]


def card(user, key, level=1, day=None, out=None, name=None, tags=None):
    """패치 축하 카드. user=None 이면 아이디 자리에 '첫날 참가자 모두' 같은 문구(name)를 넣는다."""
    out = out or os.path.join(HERE, 'cards')
    os.makedirs(out, exist_ok=True)
    H.OUT = out
    ko, en, dko, den = INFO[key]
    if key == 'landlord':
        n = max(1, int(level)) * 100
        ko, en = '지주 %s칸' % format(n, ','), 'Landlord %s' % format(n, ',')
        dko, den = '땅 %s칸 달성' % format(n, ','), 'Reached %s squares' % format(n, ',')
    elif key == 'streak':
        ko, en = '개근 %d일' % int(level), '%d-day Streak' % int(level)
        dko, den = '%d일 연속 참가' % int(level), '%d days in a row' % int(level)
    c = Card()
    label = '패치 획득 · Badge unlocked'
    f = J(46)
    tw = c.width(label, f)
    c.rrect((540 - tw / 2 - 46, 286, 540 + tw / 2 + 46, 374), 44, fill=ACCENT)
    c.text((540, 331), label, f, fill=WHITE)
    # 배지 판
    c.rrect((200, 450, 880, 1130), 64, fill=WHITE, outline=LINE, width=4)
    paste_badge(c, badge_file(key, level), 540, 790, 576)
    size = 124 if len(ko) <= 6 else 104
    c.text((540, 1244), ko, J(size), fill=INK)
    c.text((540, 1340), en, N(48, 'Bold'), fill=MUTED)
    c.text((540, 1440), dko, J(50), fill=INK)
    c.text((540, 1498), den, N(32, 'Medium'), fill=MUTED)
    who = ('@' + user) if user else (name or '')
    if who:
        f = J(60) if len(who) <= 20 else J(46)
        tw = c.width(who, f)
        c.rrect((540 - tw / 2 - 50, 1556, 540 + tw / 2 + 50, 1660), 52, fill=INK)
        c.text((540, 1607), who, f, fill=WHITE)
    if tags:
        # 스토리에서 태그할 사람을 카드에 적는다(12/25 사용자 요청). 한 줄에 한 명.
        step = 96 if len(tags) <= 3 else 78
        f = J(50 if len(tags) <= 3 else 42)
        for j, u in enumerate(tags):
            t_ = '@' + u; tw = c.width(t_, f); y = 1590 + step * j
            c.rrect((540 - tw / 2 - 40, y - step / 2 + 8, 540 + tw / 2 + 40, y + step / 2 - 8), 36, fill=INK)
            c.text((540, y), t_, f, fill=WHITE)
    foot = '@ddang.game'
    if day:
        foot = '%d일차 · Day %d   |   @ddang.game' % (day, day)
    c.text((540, 412), foot, N(30, 'Medium'), fill='#a9b3ab')
    safe = ''.join(ch if (ch.isalnum() or ch in '._-') else '_' for ch in (user or 'all'))
    fn = 'card_%s_%s%s.png' % (safe, key, ('_%d' % int(level)) if key in ('landlord', 'streak') else '')
    return c.save(fn, (1080, 1920))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'card':
        print(card(a[1], a[2], int(a[3]) if len(a) > 3 else 1, int(a[4]) if len(a) > 4 else None))
    else:
        for f in highlight_pages(os.path.join(HERE, 'highlights2')):
            print(f)
        d = os.path.join(HERE, 'cards_sample')
        for key, lv in [('pioneer', 1), ('landlord', 1), ('landlord', 5), ('streak', 7), ('giantkiller', 1), ('cutter', 1), ('conqueror', 1), ('phoenix', 1), ('caver', 1)]:
            print(card('참가자1', key, lv, 1, out=d))
        print(card(None, 'pioneer', 1, 1, out=d, name='첫날 참가자 모두 · Everyone on day one'))


# ---- 보유자 카드 (12/25 사용자 요청): 그 패치를 가진 사람 모두 + 받은 날짜, 새로 받은 사람은 NEW ----
# 일차 → 마감 날짜(월, 일). 영상을 못 올려 건너뛴 날이 있어 일차와 날짜가 하루씩 맞지 않는다. 새 일차가 생기면 추가.
DAY_DATE = {1: (12, 4), 2: (12, 5), 3: (12, 6), 4: (12, 7), 5: (12, 9), 6: (12, 10), 7: (12, 11), 8: (12, 12), 9: (12, 13),
            10: (12, 14), 11: (12, 15), 12: (12, 16), 13: (12, 17), 14: (12, 18), 15: (12, 19), 16: (12, 22), 17: (12, 23),
            18: (12, 24), 19: (12, 25), 20: (12, 26), 21: (12, 27), 22: (12, 28), 23: (12, 30), 24: (12, 31), 25: (1, 1), 26: (1, 2)}


TIERED = ('landlord', 'streak')


def holders(state, key, level=1):
    """[(일차, 아이디)] 받은 순서. 지주·개근처럼 단계가 있는 패치는 그 사람의 가장 높은 단계에만 이름을 둔다(12/25 사용자 결정)."""
    out = []
    for pl in state['players']:
        ps = [q for q in pl.get('patches', []) if q['key'] == key]
        if not ps: continue
        if key in TIERED:
            top = max(int(q.get('level', 1)) for q in ps)
            if top != int(level): continue
        for q in ps:
            if int(q.get('level', 1)) == int(level):
                out.append((int(q['day']), pl['name'])); break
    return sorted(out)


def all_patches(state):
    """보유자가 한 명이라도 있는 (key, level) 목록"""
    seen = set()
    for pl in state['players']:
        for q in pl.get('patches', []): seen.add((q['key'], int(q.get('level', 1))))
    return sorted(k for k in seen if holders(state, k[0], k[1]))


def holders_card(state, key, level=1, day=None, out=None):
    """보유자 카드. day = 이번에 새로 받은 일차(그날 받은 사람에게 NEW)."""
    out = out or os.path.join(HERE, 'cards')
    os.makedirs(out, exist_ok=True)
    H.OUT = out
    ko, en, dko, den = INFO[key]
    if key == 'landlord':
        n = max(1, int(level)) * 100
        ko, en = '지주 %s칸' % format(n, ','), 'Landlord %s' % format(n, ',')
        dko, den = '땅 %s칸 달성' % format(n, ','), 'Reached %s squares' % format(n, ',')
    elif key == 'streak':
        ko, en = '개근 %d일' % int(level), '%d-day Streak' % int(level)
        dko, den = '%d일 연속 참가' % int(level), '%d days in a row' % int(level)
    rows = holders(state, key, level)
    c = Card()
    label = '패치 보유자 · Badge holders'
    f = J(46)
    tw = c.width(label, f)
    c.rrect((540 - tw / 2 - 46, 286, 540 + tw / 2 + 46, 374), 44, fill=ACCENT)
    c.text((540, 331), label, f, fill=WHITE)
    foot = '@ddang.game'
    if day:
        foot = '%d일차 · Day %d   |   @ddang.game' % (day, day)
    c.text((540, 412), foot, N(30, 'Medium'), fill='#a9b3ab')
    c.rrect((340, 450, 740, 850), 52, fill=WHITE, outline=LINE, width=4)
    paste_badge(c, badge_file(key, level), 540, 650, 336)
    c.text((540, 940), ko, J(96 if len(ko) <= 6 else 84), fill=INK)
    c.text((540, 1016), en, N(40, 'Bold'), fill=MUTED)
    c.text((540, 1086), dko, J(40), fill=INK)
    c.text((540, 1134), den, N(28, 'Medium'), fill=MUTED)
    n = max(1, len(rows))
    top, bot = 1196, 1856
    if n <= 6:
        h = min(92.0, (bot - top) / n)
        fs = int(min(44, h * 0.52))
        fa, fd = J(fs), N(int(fs * 0.82), 'Bold')
        for j, (d_, u) in enumerate(rows):
            y = top + h * j + h / 2
            new = (day is not None and d_ == day)
            c.rrect((150, y - h / 2 + 5, 930, y + h / 2 - 5), min(34, (h - 10) / 2), fill=ACCENT if new else WHITE, outline=None if new else LINE, width=0 if new else 3)
            c.text((190, y), '@' + u, fa, fill=WHITE if new else INK, anchor='lm')
            mm, dd = DAY_DATE.get(d_, (None, None))
            ds = ('%d/%d' % (mm, dd)) if mm else ('%d일차' % d_)
            c.text((890, y), ds, fd, fill=WHITE if new else MUTED, anchor='rm')
            if new:
                dw = c.width(ds, fd)
                c.text((890 - dw - 24, y), 'NEW', N(int(fs * 0.82), 'Black'), fill=WHITE, anchor='rm')
    else:
        # 좌우 두 칸. 왼쪽→오른쪽, 위→아래 순서(받은 순서)
        nr = (n + 1) // 2
        h = min(104.0, (bot - top) / nr)
        fs = int(min(36, h * 0.36)); fa, fd = J(fs), N(int(fs * 0.74), 'Bold')
        for j, (d_, u) in enumerate(rows):
            col, r_ = j % 2, j // 2
            x0 = 110 if col == 0 else 550; x1 = x0 + 420
            y = top + h * r_ + h / 2
            new = (day is not None and d_ == day)
            c.rrect((x0, y - h / 2 + 5, x1, y + h / 2 - 5), min(30, (h - 10) / 2), fill=ACCENT if new else WHITE, outline=None if new else LINE, width=0 if new else 3)
            nm = '@' + u; f2 = fa
            if c.width(nm, fa) > 372: f2 = J(int(fs * 372 / c.width(nm, fa)))
            c.text((x0 + 26, y - h * 0.15), nm, f2, fill=WHITE if new else INK, anchor='lm')
            mm, dd = DAY_DATE.get(d_, (None, None))
            ds = ('%d/%d' % (mm, dd)) if mm else ('%d일차' % d_)
            c.text((x0 + 28, y + h * 0.22), ds, fd, fill=WHITE if new else MUTED, anchor='lm')
            if new: c.text((x1 - 26, y + h * 0.22), 'NEW', N(int(fs * 0.74), 'Black'), fill=WHITE, anchor='rm')
    fn = 'holders_%s%s.png' % (key, ('_%d' % (int(level) * 100)) if key == 'landlord' else (('_%d' % int(level)) if key == 'streak' else ''))
    return c.save(fn, (1080, 1920))
