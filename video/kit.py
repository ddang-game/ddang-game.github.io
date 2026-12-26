# -*- coding: utf-8 -*-
"""땅따먹기 영상 공통 도구 (2026-12-14 다시 씀). 칸 좌표는 0부터(x0, y0)."""
import os, math, json, subprocess, colorsys
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, N = 1080, 1920, 30, 100
PAPER, PANEL, INK, MUTED = (238, 240, 235), (255, 255, 255), (27, 34, 29), (95, 107, 98)
LINE, EMPTY, ACCENT = (207, 214, 207), (228, 233, 227), (226, 83, 27)
FD = os.path.expanduser('~/land/fonts')
_fc = {}
def F(weight, size):
    k = (weight, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(os.path.join(FD, 'NotoSansCJKkr-%s.otf' % weight), int(size))
    return _fc[k]
def J(size):
    k = ('J', int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(os.path.join(FD, 'Jua.ttf'), max(1, int(size)))
    return _fc[k]
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(k): k = clamp(k); return k * k * (3 - 2 * k)
def ease_out(k): k = clamp(k); return 1 - (1 - k) ** 3
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= b)
def pop(k):
    k = clamp(k)
    return 0 if k <= 0 else (1 + 0.12 * math.sin(k * math.pi)) * ease_out(k)
def mix(a, b, k): k = clamp(k); return tuple(int(round(a[i] + (b[i] - a[i]) * k)) for i in range(3))
try:
    import sys as _s; _s.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from colors import color_of as _site_color
except Exception: _site_color = None
def color_of(i):
    if _site_color: return tuple(_site_color(i))
    h = (i * 137.508) % 360; s = 55 + (i * 7 % 3) * 12; l = 44 + (i * 5 % 4) * 7
    r, g, b = colorsys.hls_to_rgb(h / 360.0, l / 100.0, s / 100.0)
    return (int(r * 255), int(g * 255), int(b * 255))
def text_c(d, xy, s, font, fill=INK, anchor='mm'): d.text(xy, s, font=font, fill=fill, anchor=anchor)
def rrect(d, box, r, fill=None, outline=None, width=0): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

MAP_X, MAP_Y, MAP_S = 110, 400, 860
BELOW, CAP_Y = MAP_Y + MAP_S + 46, 1548
VAULTS, CAVES, MYST, BOARD = [], [], [], [100]
class View:
    def __init__(self, vx=0.0, vy=0.0, span=100.0): self.vx, self.vy, self.span = vx, vy, span
    @property
    def cell(self): return MAP_S / self.span
    def px(self, x, y): return MAP_X + (x - self.vx) * self.cell, MAP_Y + (y - self.vy) * self.cell
def lerp_view(a, b, k): return View(a.vx + (b.vx - a.vx) * k, a.vy + (b.vy - a.vy) * k, a.span + (b.span - a.span) * k)

def draw_map(img, view, cells, show_special=True, vault_pulse=0.0, cave_pulse=0.0):
    d = ImageDraw.Draw(img)
    rrect(d, (MAP_X - 14, MAP_Y - 14, MAP_X + MAP_S + 14, MAP_Y + MAP_S + 14), 26, fill=PANEL, outline=LINE, width=2)
    layer = Image.new('RGB', (MAP_S, MAP_S), EMPTY); ld = ImageDraw.Draw(layer)
    c = view.cell
    x0, y0 = int(math.floor(view.vx)), int(math.floor(view.vy))
    x1, y1 = int(math.ceil(view.vx + view.span)), int(math.ceil(view.vy + view.span))
    vis = [(x, y, col) for (x, y), col in cells.items() if x0 - 1 <= x <= x1 and y0 - 1 <= y <= y1]
    for x, y, col in vis:
        ax, ay = (x - view.vx) * c, (y - view.vy) * c
        ld.rectangle((math.floor(ax), math.floor(ay), math.ceil(ax + c) - 1, math.ceil(ay + c) - 1), fill=col)
    if c >= 5:
        gcol = mix(EMPTY, (200, 208, 200), clamp((c - 5) / 10))
        for x in range(max(0, x0), min(BOARD[0], x1) + 1):
            X = (x - view.vx) * c; ld.line((X, 0, X, MAP_S), fill=gcol, width=1)
        for y in range(max(0, y0), min(BOARD[0], y1) + 1):
            Y = (y - view.vy) * c; ld.line((0, Y, MAP_S, Y), fill=gcol, width=1)
        for x, y, col in vis:
            ax, ay = (x - view.vx) * c, (y - view.vy) * c
            ex = 0 if cells.get((x + 1, y)) == col else 2
            ey = 0 if cells.get((x, y + 1)) == col else 2
            ld.rectangle((math.floor(ax) + 1, math.floor(ay) + 1, math.ceil(ax + c) - ex, math.ceil(ay + c) - ey), fill=col)
    mask = Image.new('L', (MAP_S, MAP_S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, MAP_S - 1, MAP_S - 1), 14, fill=255)
    img.paste(layer, (MAP_X, MAP_Y), mask)
    if show_special:
        r = max(c * 0.42, 9)
        for (x, y) in CAVES: mark(d, view, x, y, 'cave', r, cave_pulse)
        for (x, y) in VAULTS: mark(d, view, x, y, 'vault', r, vault_pulse)
        for (x, y) in MYST: mark(d, view, x, y, 'myst', r)

def mark(d, view, x, y, kind, r, pulse=0.0):
    cx, cy = view.px(x + 0.5, y + 0.5)
    if not (MAP_X + r <= cx <= MAP_X + MAP_S - r and MAP_Y + r <= cy <= MAP_Y + MAP_S - r): return
    if pulse > 0:
        rr = r * (1.6 + 1.4 * pulse)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=mix(PANEL, ACCENT if kind == 'vault' else INK, 0.55 * (1 - pulse)), width=5)
    if kind == 'cave':
        d.ellipse((cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3), fill=PANEL)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
        d.ellipse((cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45), outline=PANEL, width=2)
    elif kind == 'myst':
        q = r * 1.05
        d.rectangle((cx - q - 3, cy - q - 3, cx + q + 3, cy + q + 3), fill=INK)
        d.rectangle((cx - q, cy - q, cx + q, cy + q), fill=PANEL)
        text_c(d, (cx, cy), '?', F('Black', max(10, int(q * 1.7))), INK)
    else:
        q = r * 1.15
        d.polygon([(cx, cy - q - 3), (cx + q + 3, cy), (cx, cy + q + 3), (cx - q - 3, cy)], fill=INK)
        d.polygon([(cx, cy - q), (cx + q, cy), (cx, cy + q), (cx - q, cy)], fill=ACCENT)
        d.polygon([(cx, cy - q * 0.4), (cx + q * 0.4, cy), (cx, cy + q * 0.4), (cx - q * 0.4, cy)], fill=PANEL)

def new_frame(): return Image.new('RGB', (W, H), PAPER)
def jheader(d, kicker, title, t_in, t):
    k = ease_out(prog(t, t_in, t_in + 0.3))
    text_c(d, (W / 2, 176), kicker.replace(' · ', '  '), J(40), mix(PAPER, ACCENT, k))
    text_c(d, (W / 2, 282 + (1 - k) * 16), title, J(96), mix(PAPER, INK, k))
def pill(d, cx, cy, s, fill, fnt, k, fg=PANEL):
    if k <= 0: return
    a = pop(k); w = d.textlength(s, font=fnt); h = fnt.size
    pw, ph = (w / 2 + h * 0.62) * a, h * 0.82 * a
    rrect(d, (cx - pw, cy - ph, cx + pw, cy + ph), ph, fill=fill)
    if a > 0.6: text_c(d, (cx, cy - h * 0.04), s, fnt, fg)
def dot(d, v, x, y, col, k, big=13):
    cx, cy = v.px(x + 0.5, y + 0.5); r = big * pop(k)
    if r > 1:
        d.ellipse((cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), fill=PANEL)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    return cx, cy
def tag(d, cx, cy, s, k, side=1, fnt=None, fill=INK):
    if k <= 0: return
    fnt = fnt or F('Bold', 34)
    w = d.textlength(s, font=fnt); a = ease_out(k); h = fnt.size
    x0 = cx + 26 if side > 0 else cx - 26 - w - 44
    x0 = max(MAP_X + 6, min(MAP_X + MAP_S - w - 50, x0))
    y0 = cy - h * 0.85 + (1 - a) * 14
    rrect(d, (x0, y0, x0 + w + 44, y0 + h * 1.7), h * 0.85, fill=mix(PANEL, fill, a), outline=PANEL, width=3)
    text_c(d, (x0 + 22 + w / 2, y0 + h * 0.8), s, fnt, mix(fill, PANEL, a))
def big_arrow(d, cx, cy, dx, dy, L, col):
    hw, hl, th = L * 0.36, L * 0.42, L * 0.2
    ax, ay = cx - dx * L / 2, cy - dy * L / 2; bx, by = cx + dx * L / 2, cy + dy * L / 2
    mx, my = bx - dx * hl, by - dy * hl; px, py = -dy, dx
    d.polygon([(ax + px * th / 2, ay + py * th / 2), (mx + px * th / 2, my + py * th / 2), (mx + px * hw, my + py * hw), (bx, by),
               (mx - px * hw, my - py * hw), (mx - px * th / 2, my - py * th / 2), (ax - px * th / 2, ay - py * th / 2)], fill=col)
    d.ellipse((ax - th / 2, ay - th / 2, ax + th / 2, ay + th / 2), fill=col)
def draw_cap(img, caps, nlen, lead, t):
    d = ImageDraw.Draw(img); cur = None
    for ko, en, st in caps:
        if t >= lead + st - 0.05: cur = (ko, en, st)
    if not cur or t > lead + nlen + 0.45: return
    ko, en, st = cur; k = ease_out(prog(t, lead + st - 0.05, lead + st + 0.15))
    fk, fe = F('Bold', 46), F('Medium', 34)
    w = max(d.textlength(ko, font=fk), d.textlength(en, font=fe)) + 80
    w = min(w, W - 40); y = CAP_Y + (1 - k) * 12
    rrect(d, (W / 2 - w / 2, y - 76, W / 2 + w / 2, y + 76), 30, fill=INK)
    text_c(d, (W / 2, y - 24), ko, fk, PANEL); text_c(d, (W / 2, y + 36), en, fe, (255, 190, 150))
def wav_len(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
def render_scene(fn, dur, out):
    n = int(round(dur * FPS)); tmp = out + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() != 0: raise SystemExit('ffmpeg failed ' + out)
    os.replace(tmp, out); print('ok', out, n)
def decode_grid(gs, size):
    g = []
    for tok in gs.split():
        a, b = tok.split(':'); g += [None if a == '-' else int(a)] * int(b)
    land = {}
    for i, o in enumerate(g):
        if o is not None: land.setdefault(o, []).append((i % size, i // size))
    return g, land
def load_state(path, set_specials=True):
    st = json.load(open(path)); S = st.get('size', 100); BOARD[0] = S
    g, land = decode_grid(st['grid'], S)
    if set_specials:
        VAULTS[:] = [(v % S, v // S) for v in st['specials']['vaults']]
        MYST[:] = [(v % S, v // S) for v in st['specials'].get('mystery', [])]
        # 이미 쓰인 동굴은 지도에 그리지 않는다(12/26 사용자 결정: 발동한 특수 칸은 지도에서 지움)
        CAVES[:] = [(c[k] % S, c[k] // S) for c in st['specials']['caves'] if not c.get('used') for k in ('a', 'b')]
    return st, g, land
def window(land, margin=25, least=100):
    """땅이 있는 곳과 둘레만 보이는 정사각형 창(10칸 단위)"""
    xs = [c[0] for cs in land.values() for c in cs]; ys = [c[1] for cs in land.values() for c in cs]
    S = BOARD[0]
    span = max(max(xs) - min(xs) + 1, max(ys) - min(ys) + 1) + 2 * margin
    span = min(S, max(least, int(math.ceil(span / 10.0)) * 10))
    cx, cy = (min(xs) + max(xs) + 1) / 2.0, (min(ys) + max(ys) + 1) / 2.0
    return View(clamp(cx - span / 2.0, 0, S - span), clamp(cy - span / 2.0, 0, S - span), span)
