import math, random, os

def fx(v):
    return ('%.2f' % v).rstrip('0').rstrip('.')

def stops_xml(stops):
    out = []
    for st in stops:
        a = st[2] if len(st) > 2 else 1
        out.append('<stop offset="%s" stop-color="%s" stop-opacity="%s"/>' % (st[0], st[1], a))
    return ''.join(out)

def lin(i, x1, y1, x2, y2, stops, units='userSpaceOnUse'):
    return '<linearGradient id="%s" gradientUnits="%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>' % (
        i, units, x1, y1, x2, y2, stops_xml(stops))

def rad(i, cx, cy, r, stops, units='userSpaceOnUse'):
    return '<radialGradient id="%s" gradientUnits="%s" cx="%s" cy="%s" r="%s">%s</radialGradient>' % (
        i, units, cx, cy, r, stops_xml(stops))

class Svg:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.defs, self.body = [], []
    def d(self, x): self.defs.append(x)
    def a(self, x): self.body.append(x)
    def render(self):
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
                '<defs>%s</defs>%s</svg>') % (self.w, self.h, self.w, self.h, ''.join(self.defs), ''.join(self.body))

GOLD = '#F3B63F'; GOLD_L = '#FFD98A'; GOLD_D = '#B8741A'
TEAL = '#35D6C4'; CORAL = '#FF8A80'; LAPIS = '#8CA6FF'
INK = '#070D13'

def feather(x0, y0, ang_deg, length, w0, w1, curl=0.0, n=22):
    """Tapered blade with a rounded tip. Starts at (x0, y0), heads at ang_deg (up is positive),
    the tip bends upward by curl px. Returns an SVG path string."""
    a = math.radians(ang_deg)
    dx, dy = math.cos(a), -math.sin(a)
    def C(t):
        return (x0 + length * t * dx, y0 + length * t * dy - curl * t * t)
    def T(t):
        tx, ty = length * dx, length * dy - 2 * curl * t
        m = math.hypot(tx, ty)
        return tx / m, ty / m
    left, right = [], []
    for k in range(n + 1):
        t = k / n
        cx, cy = C(t)
        tx, ty = T(t)
        nx, ny = -ty, tx
        w = (w0 * (1 - t) + w1 * t) / 2
        left.append((cx + nx * w, cy + ny * w))
        right.append((cx - nx * w, cy - ny * w))
    tx, ty = T(1)
    cx, cy = C(1)
    r = w1 / 2
    ang0 = math.atan2(ty, tx)
    cap = []
    for k in range(1, 8):
        th = ang0 + math.pi / 2 - math.pi * k / 8
        cap.append((cx + r * math.cos(th), cy + r * math.sin(th)))
    pts = left + cap + right[::-1]
    d = 'M' + ' L'.join('%s,%s' % (fx(px), fx(py)) for px, py in pts) + ' Z'
    center = [C(k / n) for k in range(n + 1)]
    return d, center

def mid_disp(rnd, depth, rough):
    n = 2 ** depth
    ys = [0.0] * (n + 1)
    ys[0] = rnd.uniform(-0.3, 0.3)
    ys[n] = rnd.uniform(-0.3, 0.3)
    step, scale = n, 1.0
    while step > 1:
        half = step // 2
        for i in range(half, n, step):
            ys[i] = (ys[i - half] + ys[i + half]) / 2 + rnd.uniform(-1, 1) * scale
        scale *= rough
        step = half
    lo, hi = min(ys), max(ys)
    return [(y - lo) / (hi - lo) for y in ys]

def ridge_path(seed, x0, x1, base_y, amp, bottom, depth=6, rough=0.52, shape=None):
    rnd = random.Random(seed)
    ys = mid_disp(rnd, depth, rough)
    n = len(ys) - 1
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        k = shape(x) if shape else 1.0
        pts.append((x, base_y - amp * k * ys[i]))
    return 'M%s,%s ' % (fx(x0), fx(bottom)) + ' '.join('L%s,%s' % (fx(px), fx(py)) for px, py in pts) + ' L%s,%s Z' % (fx(x1), fx(bottom)), pts

def rosette_petal(r0, r1, w):
    L = r1 - r0
    return ('M%s,%s C%s,%s %s,%s %s,0 C%s,%s %s,%s %s,%s Z' % (
        fx(r0), fx(-w / 2), fx(r0 + L * 0.45), fx(-w * 0.75), fx(r0 + L * 0.82), fx(-w * 0.40), fx(r1),
        fx(r0 + L * 0.82), fx(w * 0.40), fx(r0 + L * 0.45), fx(w * 0.75), fx(r0), fx(w / 2)))
