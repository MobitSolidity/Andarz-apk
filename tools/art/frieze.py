"""Strip of the advice card: twelve-petal rosettes between candlesticks that climb from left to right."""
from common import *

W, H = 1800, 300

def rosette(cx, cy, sc=1.0):
    """12-petal rosette in the manner of the Persepolis friezes."""
    g = ['<g transform="translate(%s,%s) scale(%s)">' % (cx, cy, sc)]
    g.append('<circle r="64" fill="#0B1A30" stroke="%s" stroke-opacity=".85" stroke-width="3"/>' % GOLD)
    for k in range(12):
        g.append('<path transform="rotate(%d)" d="%s" fill="url(#petal)" stroke="#0A1228" stroke-width="1.6" stroke-linejoin="round"/>' % (
            k * 30 - 90, rosette_petal(15, 57, 27)))
    for k in range(12):
        g.append('<path transform="rotate(%d)" d="%s" fill="#0B1A30" stroke="%s" stroke-opacity=".85" stroke-width="1.6" stroke-linejoin="round"/>' % (
            k * 30 - 75, rosette_petal(13, 36, 15), GOLD_L))
    g.append('<circle r="11" fill="%s"/><circle r="17" fill="none" stroke="%s" stroke-width="2.4"/>' % (GOLD, TEAL))
    g.append('</g>')
    return ''.join(g)

def build():
    s = Svg(W, H)
    rnd = random.Random(31)
    s.d(lin('bg', 0, 0, W, 0, [(0, '#0A1730'), (0.5, '#0F2C3F'), (1, '#0A1730')]))
    s.d(lin('petal', 0, 0, 1, 1, [(0, '#FFE6AA'), (0.6, '#F3B63F'), (1, '#C98A25')], 'objectBoundingBox'))
    s.d('<filter id="bl" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>')
    s.a('<rect width="%d" height="%d" fill="url(#bg)"/>' % (W, H))
    # borders: a heavy line, a hairline, and a chain of pearls on the inner side
    for y, w1, o in [(56, 3, .9), (68, 1.5, .4), (232, 1.5, .4), (244, 3, .9)]:
        s.a('<path d="M0,%s H%s" stroke="%s" stroke-opacity="%s" stroke-width="%s"/>' % (y, W, GOLD, o, w1))
    pearls = []
    x = 12
    while x < W:
        pearls.append('<circle cx="%s" cy="80" r="2.6"/><circle cx="%s" cy="220" r="2.6"/>' % (x, x))
        x += 20
    s.a('<g fill="%s" fill-opacity=".55">%s</g>' % (GOLD_L, ''.join(pearls)))

    # candles: a rising series, three per cluster
    rosettes = [150 + 300 * k for k in range(6)]
    clusters = [300 + 300 * k for k in range(5)]
    n = 20
    series = []
    v = 0.16
    for i in range(n):
        target = 0.16 + 0.70 * ((i + 1) / float(n))
        nv = target + rnd.uniform(-0.17, 0.17)
        nv = min(max(nv, 0.10), 0.92)
        hi = max(v, nv) + rnd.uniform(0.04, 0.10)
        lo = min(v, nv) - rnd.uniform(0.04, 0.10)
        series.append((v, nv, min(hi, 0.99), max(lo, 0.0)))
        v = nv
    y_of = lambda t: 214 - t * 124
    closes = []
    candles = []
    for ci, cxk in enumerate(clusters):
        for j in range(4):
            o, c, hi, lo = series[ci * 4 + j]
            x = cxk + (j - 1.5) * 36
            col = TEAL if c >= o else CORAL
            yo, yc = y_of(o), y_of(c)
            top, bot = min(yo, yc), max(yo, yc)
            bot = max(bot, top + 10)
            candles.append('<path d="M%s,%s V%s" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>' % (x, y_of(hi), y_of(lo), col))
            candles.append('<rect x="%s" y="%s" width="24" height="%s" rx="4" fill="%s"/>' % (x - 12, top, bot - top, col))
            closes.append((x, yc))
    pts = [(0, y_of(0.12))] + closes + [(W, y_of(0.93))]
    pl = ' '.join('%s,%s' % (fx(px), fx(py)) for px, py in pts)
    s.a('<polyline points="%s" fill="none" stroke="%s" stroke-width="10" stroke-linejoin="round" opacity=".35" filter="url(#bl)"/>' % (pl, GOLD))
    s.a('<polyline points="%s" fill="none" stroke="%s" stroke-opacity=".9" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>' % (pl, GOLD_L))
    s.a(''.join(candles))
    for cx in rosettes:
        s.a(rosette(cx, 150))
    return s.render()

if __name__ == '__main__':
    open('frieze.svg', 'w').write(build())
    print('frieze.svg written')
