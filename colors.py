# 땅 색 (사이트의 colors.js와 같은 결과). color_of(id) -> (r, g, b)
LEGACY_MAX = 25
OVERRIDE = {14: '#338c21', 23: '#7b218c', 24: '#ca2191', 25: '#caca21', 22: '#54de99', 21: '#33218c'}
PALETTE = ['#ca2121', '#ca5921', '#ca9121', '#caca21', '#91ca21', '#59ca21', '#21ca21', '#21ca59', '#21ca91', '#21caca', '#2191ca', '#2159ca', '#2121ca', '#5921ca', '#9121ca', '#ca21ca', '#ca2191', '#ca2159', '#de6b54', '#de9954', '#dec754', '#c7de54', '#99de54', '#6bde54', '#54de6b', '#54de99', '#54dec7', '#54c7de', '#5499de', '#546bde', '#6b54de', '#9954de', '#c754de', '#de54c7', '#de5499', '#de546b', '#8c3321', '#8c5721', '#8c7b21', '#7b8c21', '#578c21', '#338c21', '#218c33', '#218c57', '#218c7b', '#217b8c', '#21578c', '#21338c', '#33218c', '#57218c', '#7b218c', '#8c217b', '#8c2157', '#8c2133']
_table = []
def _hex(h): return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))
def _legacy(i):
    h = (i * 137.508) % 360; s = (55 + (i * 7 % 3) * 12) / 100.0; l = (44 + (i * 5 % 4) * 7) / 100.0
    a = s * min(l, 1 - l)
    def f(n):
        k = (n + h / 30) % 12
        return int((l - a * max(-1, min(k - 3, min(9 - k, 1)))) * 255 + 0.5)
    return (f(0), f(8), f(4))
def _dist(a, b):
    rm = (a[0] + b[0]) >> 1; dr, dg, db = a[0] - b[0], a[1] - b[1], a[2] - b[2]
    return (((512 + rm) * dr * dr) >> 8) + 4 * dg * dg + (((767 - rm) * db * db) >> 8)
def color_of(i):
    while len(_table) <= i:
        n = len(_table)
        if n in OVERRIDE: c = _hex(OVERRIDE[n])
        elif n <= LEGACY_MAX: c = _legacy(n)
        else:
            best, c = -1, None
            for hx in PALETTE:
                p = _hex(hx); m = min(_dist(p, t) for t in _table)
                if m > best: best, c = m, p
        _table.append(c)
    return _table[i]
