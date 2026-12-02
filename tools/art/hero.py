"""Welcome picture of Andarz: the winged sun over the colonnade of Persepolis, whose steps rise like the bars of a chart.

Drawn by this script (no stock image). OX, OY and R are used by OnboardingScreen.kt (ART_DISK_Y is OY)."""
from common import *

W, H = 1170, 1500
OX, OY, R = 585, 850, 190      # centre and outer radius of the winged disk (OnboardingScreen.kt uses the same numbers)

def column(cx, by, h, side):
    g = []
    top = by - h
    cap_h = 98
    yt = top + cap_h                    # top of the shaft
    yb = by - 34                        # bottom of the shaft
    # plinth and bell-shaped base
    g.append('<rect x="%s" y="%s" width="88" height="14" rx="2" fill="url(#stone)"/>' % (cx - 44, by - 14))
    g.append('<path d="M%s,%s C%s,%s %s,%s %s,%s L%s,%s C%s,%s %s,%s %s,%s Z" fill="url(#stone)"/>' % (
        cx - 32, by - 14, cx - 32, by - 24, cx - 24, by - 30, cx - 21, by - 34,
        cx + 21, by - 34, cx + 24, by - 30, cx + 32, by - 24, cx + 32, by - 14))
    # shaft with flutes
    g.append('<path d="M%s,%s L%s,%s L%s,%s L%s,%s Z" fill="url(#shaft)"/>' % (cx - 20, yb, cx + 20, yb, cx + 17, yt, cx - 17, yt))
    for o in (-16, -8, 0, 8, 16):
        g.append('<path d="M%s,%s L%s,%s" stroke="#070C18" stroke-opacity=".55" stroke-width="2.4"/>' % (cx + o, yb, cx + o * .85, yt))
        g.append('<path d="M%s,%s L%s,%s" stroke="#FFFFFF" stroke-opacity=".07" stroke-width="1.6"/>' % (cx + o + 2.4, yb, cx + o * .85 + 2.1, yt))
    # rim light on the side that faces the sun
    sx = cx + side * 19
    g.append('<path d="M%s,%s L%s,%s" stroke="%s" stroke-opacity=".55" stroke-width="3"/>' % (sx, yb, cx + side * 16, yt, GOLD_L))
    # capital: neck rings, palm calyx, volutes, abacus, horns
    g.append('<rect x="%s" y="%s" width="42" height="5" fill="url(#stone)"/>' % (cx - 21, yt - 5))
    g.append('<rect x="%s" y="%s" width="42" height="5" fill="url(#stone)"/>' % (cx - 21, yt - 13))
    g.append('<path d="M%s,%s L%s,%s L%s,%s L%s,%s Z" fill="url(#stone)"/>' % (cx - 21, yt - 13, cx + 21, yt - 13, cx + 33, yt - 44, cx - 33, yt - 44))
    for k in range(-3, 4):
        g.append('<path d="M%s,%s L%s,%s" stroke="#070C18" stroke-opacity=".5" stroke-width="2"/>' % (cx + k * 5.5, yt - 14, cx + k * 9, yt - 43))
    g.append('<rect x="%s" y="%s" width="80" height="14" rx="3" fill="url(#stone)"/>' % (cx - 40, yt - 58))
    for sgn in (-1, 1):
        vx, vy = cx + sgn * 38, yt - 51
        g.append('<circle cx="%s" cy="%s" r="13" fill="url(#stone)" stroke="#070C18" stroke-opacity=".6" stroke-width="2"/>' % (vx, vy))
        g.append('<circle cx="%s" cy="%s" r="7" fill="none" stroke="#070C18" stroke-opacity=".7" stroke-width="2"/>' % (vx, vy))
        g.append('<circle cx="%s" cy="%s" r="2.6" fill="#070C18" fill-opacity=".8"/>' % (vx, vy))
    g.append('<rect x="%s" y="%s" width="84" height="14" rx="2" fill="url(#stone)"/>' % (cx - 42, yt - 72))
    g.append('<path d="M%s,%s L%s,%s" stroke="%s" stroke-opacity=".9" stroke-width="2.6" stroke-linecap="round"/>' % (cx - 41, yt - 72, cx + 41, yt - 72, GOLD))
    for sgn in (-1, 1):
        g.append('<path d="M%s,%s C%s,%s %s,%s %s,%s C%s,%s %s,%s %s,%s Z" fill="url(#stone)"/>' % (
            cx + sgn * 38, yt - 72, cx + sgn * 46, yt - 84, cx + sgn * 40, yt - 96, cx + sgn * 28, yt - 98,
            cx + sgn * 36, yt - 92, cx + sgn * 34, yt - 82, cx + sgn * 30, yt - 72))
    return ''.join(g)

def build():
    s = Svg(W, H)
    rnd = random.Random(11)
    s.d(lin('sky', 0, 0, 0, 1420, [(0, '#050913'), (0.26, '#091330'), (0.50, '#102257'), (0.68, '#232E68'),
                                    (0.79, '#5A3F6B'), (0.87, '#B6604B'), (0.94, '#EE9A45'), (1, '#F6BE5A')]))
    s.a('<rect width="%d" height="%d" fill="url(#sky)"/>' % (W, H))
    s.d(rad('hz', .5, .5, .5, [(0, '#FFC864', .85), (0.45, '#F08A3C', .45), (1, '#F08A3C', 0)], 'objectBoundingBox'))
    s.a('<ellipse cx="585" cy="1270" rx="820" ry="260" fill="url(#hz)"/>')

    # stars
    st = []
    for _ in range(190):
        x = rnd.uniform(10, W - 10)
        y = 1000 * rnd.random() ** 1.35
        if math.hypot(x - OX, y - OY) < 310:
            continue
        r = rnd.choice([0.9, 1.1, 1.3, 1.6, 2.0])
        a = rnd.uniform(.25, .9) * max(0.05, 1 - y / 1100)
        col = rnd.choice(['#FFFFFF', '#CFE0FF', '#FFE9C2'])
        st.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" opacity="%.2f"/>' % (x, y, r, col, a))
    s.a(''.join(st))
    for (x, y, r) in [(120, 360, 15), (1010, 260, 12), (330, 640, 10), (905, 560, 13), (210, 130, 11), (780, 90, 9), (1075, 700, 9)]:
        s.a('<path d="M%s,%s L%s,%s L%s,%s L%s,%s L%s,%s L%s,%s L%s,%s L%s,%s Z" fill="#FFF3D6" opacity=".85"/>' % (
            x, y - r, x + r * .16, y - r * .16, x + r, y, x + r * .16, y + r * .16, x, y + r, x - r * .16, y + r * .16, x - r, y, x - r * .16, y - r * .16))

    # rays of the farr and the halo rings
    rays = []
    for k in range(72):
        th = 2 * math.pi * k / 72
        half = math.radians(1.15 if k % 2 == 0 else 0.5)
        ro = 1400
        rays.append('M%s,%s L%.1f,%.1f L%.1f,%.1f Z' % (OX, OY, OX + ro * math.cos(th - half), OY + ro * math.sin(th - half),
                                                       OX + ro * math.cos(th + half), OY + ro * math.sin(th + half)))
    s.d(rad('rayg', OX, OY, 1000, [(0.12, '#FFD98A', .15), (0.55, '#FFD98A', .05), (1, '#FFD98A', 0)]))
    s.a('<path d="%s" fill="url(#rayg)"/>' % ' '.join(rays))
    for r, op, dash in [(252, .16, ''), (322, .12, '3 14'), (414, .08, ''), (520, .05, '2 16')]:
        s.a('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-opacity="%s" stroke-width="1.6"%s/>' % (
            OX, OY, r, GOLD_L, op, (' stroke-dasharray="%s"' % dash) if dash else ''))
    s.d(rad('dg', OX, OY, 430, [(0, '#35D6C4', .34), (0.35, '#2B9FB5', .17), (0.7, '#F3B63F', .06), (1, '#F3B63F', 0)]))
    s.a('<circle cx="%s" cy="%s" r="430" fill="url(#dg)"/>' % (OX, OY))

    # chart grid behind the colonnade
    for y in (975, 1115, 1255):
        s.a('<path d="M60,%s H1110" stroke="#FFFFFF" stroke-opacity=".08" stroke-width="1.6" stroke-dasharray="4 12"/>' % y)

    # mountains
    def valley(x):
        return 0.42 + 0.58 * (abs(x - OX) / 585.0) ** 1.25
    d1, _ = ridge_path(5, -20, W + 20, 1345, 215, 1500, shape=valley)
    s.d(lin('m1', 0, 1130, 0, 1400, [(0, '#2E3A74'), (1, '#161F42')]))
    s.a('<path d="%s" fill="url(#m1)"/>' % d1)
    d2, _ = ridge_path(9, -20, W + 20, 1410, 150, 1500, shape=valley)
    s.d(lin('m2', 0, 1250, 0, 1450, [(0, '#18224A'), (1, '#0B1128')]))
    s.a('<path d="%s" fill="url(#m2)"/>' % d2)
    s.d(lin('haze', 0, 1180, 0, 1420, [(0, '#F6BE5A', 0), (0.7, '#F08A3C', .30), (1, '#F08A3C', 0)]))
    s.a('<rect x="0" y="1180" width="%d" height="240" fill="url(#haze)"/>' % W)

    # wings
    s.d(lin('fg', 0, 0, 1, 0, [(0, '#FFE6AA'), (0.5, '#F3B63F'), (1, '#B8741A', .9)], 'objectBoundingBox'))
    s.d(lin('fg2', 0, 0, 1, 0, [(0, '#FFF3D2'), (1, '#F6C65A')], 'objectBoundingBox'))
    fan = (OX + 70, OY + 8)
    outer = []
    n = 11
    for k in range(n):
        a = -26 + k * (56.0 / (n - 1))
        L = 215 + 125 * math.cos(math.radians((a - 3) * 90 / 32))
        curl = 14 + (a + 26) * 0.3
        outer.append((fan[0], fan[1], a, L, 34, 16, curl))
    inner = []
    m = 10
    for k in range(m):
        a = -23 + k * (56.0 / (m - 1))
        L = 0.55 * (215 + 125 * math.cos(math.radians((a - 3) * 90 / 32))) + 30
        inner.append((OX + 112, OY + 6, a, L, 38, 22, 8 + (a + 23) * .2))
    wing = []
    for (x0, y0, a, L, w0, w1, curl) in outer:
        d, c = feather(x0, y0, a, L, w0, w1, curl)
        wing.append('<path d="%s" fill="url(#fg)" stroke="#0A1228" stroke-width="2.4" stroke-linejoin="round"/>' % d)
        wing.append('<path d="M%s" fill="none" stroke="#FFF1C8" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/>' % (
            ' L'.join('%s,%s' % (fx(px), fx(py)) for px, py in c[3:19])))
    for (x0, y0, a, L, w0, w1, curl) in inner:
        d, c = feather(x0, y0, a, L, w0, w1, curl)
        wing.append('<path d="%s" fill="url(#fg2)" stroke="#0A1228" stroke-width="2.4" stroke-linejoin="round"/>' % d)
    wing = ''.join(wing)
    s.d('<filter id="bl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="26"/></filter>')
    s.a('<g filter="url(#bl)" opacity=".38" fill="#F3B63F"><g>%s</g><g transform="translate(%d,0) scale(-1,1)">%s</g></g>' % (
        ''.join('<path d="%s"/>' % feather(*o)[0] for o in outer), 2 * OX, ''.join('<path d="%s"/>' % feather(*o)[0] for o in outer)))
    s.a('<g>%s</g><g transform="translate(%d,0) scale(-1,1)">%s</g>' % (wing, 2 * OX, wing))

    # disk
    s.d(rad('dk', OX, OY, R, [(0, '#10424F'), (0.55, '#0B1C34'), (1, '#070F20')]))
    s.d(lin('gr', OX - R, OY - R, OX + R, OY + R, [(0, '#FFE6AA'), (0.5, '#F3B63F'), (1, '#B8741A')]))
    s.a('<circle cx="%s" cy="%s" r="%s" fill="url(#dk)"/>' % (OX, OY, R))
    s.a('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="url(#gr)" stroke-width="9"/>' % (OX, OY, R - 4))
    s.a('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-opacity=".5" stroke-width="2"/>' % (OX, OY, R + 11, GOLD_L))
    s.a('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-opacity=".5" stroke-width="2"/>' % (OX, OY, R - 24, GOLD_L))
    ticks = []
    for i in range(41):
        ang = 220 + i * 2.5                      # screen angle, 270 is straight up
        th = math.radians(ang)
        long = (i % 5 == 0)
        r0, r1 = R + 26, R + (50 if long else 38)
        op = .95 - 0.55 * abs(ang - 270) / 50.0
        ticks.append('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-opacity="%.2f" stroke-width="%s" stroke-linecap="round"/>' % (
            OX + r0 * math.cos(th), OY + r0 * math.sin(th), OX + r1 * math.cos(th), OY + r1 * math.sin(th), TEAL, op, 4 if long else 2.8))
    s.a(''.join(ticks))

    # colonnade as a bar chart
    cols = [135, 315, 495, 675, 855, 1035]
    bases = [1475, 1425, 1440, 1370, 1330, 1285]
    COLH = 280
    s.d(lin('stone', 0, 0, 0, 1, [(0, '#32456E'), (1, '#18223C')], 'objectBoundingBox'))
    s.d(lin('shaft', 0, 0, 1, 0, [(0, '#141D33'), (0.42, '#31456F'), (1, '#121A2E')], 'objectBoundingBox'))
    s.d(lin('bar', 0, 0, 0, 1, [(0, '#223256'), (1, '#0B1224')], 'objectBoundingBox'))
    steps = []
    for cx, by in zip(cols, bases):
        steps.append('<rect x="%s" y="%s" width="180" height="%s" fill="url(#bar)"/>' % (cx - 90, by, H - by))
        steps.append('<rect x="%s" y="%s" width="180" height="9" fill="#34476F" fill-opacity=".8"/>' % (cx - 90, by))
        steps.append('<path d="M%s,%s H%s" stroke="%s" stroke-width="3" stroke-opacity=".9"/>' % (cx - 90, by + 1, cx + 90, GOLD))
        yy = by + 44
        while yy < H:
            steps.append('<path d="M%s,%s H%s" stroke="#000" stroke-opacity=".22" stroke-width="2"/>' % (cx - 90, yy, cx + 90))
            yy += 44
        steps.append('<rect x="%s" y="%s" width="10" height="%s" fill="#000" fill-opacity=".28"/>' % (cx + 80, by, H - by))
    s.a('<rect x="0" y="%s" width="46" height="%s" fill="url(#bar)"/>' % (bases[0], H - bases[0]))
    s.a('<rect x="1124" y="%s" width="46" height="%s" fill="url(#bar)"/>' % (bases[-1], H - bases[-1]))
    wd = []
    wr = random.Random(23)
    for cx, by in zip(cols, bases):
        if H - by < 90:
            continue
        for row in range(3):
            yy = by + 30 + row * 44
            if yy > H - 34:
                break
            x = cx - 76
            while x < cx + 58:
                kind = wr.choice('vvhd')
                if kind == 'v':
                    wd.append('M%s,%s h8 l-4,20 z' % (fx(x), fx(yy)))
                    x += 16
                elif kind == 'h':
                    wd.append('M%s,%s l20,4 l-20,4 z' % (fx(x), fx(yy + 6)))
                    x += 28
                else:
                    wd.append('M%s,%s l16,5 l-16,5 z M%s,%s h7 l-3.5,16 z' % (fx(x), fx(yy + 2), fx(x + 22), fx(yy - 4)))
                    x += 36
                if wr.random() < .28:
                    x += 20
    steps.append('<path d="%s" fill="#9FB4E6" fill-opacity=".16"/>' % ' '.join(wd))
    s.a(''.join(steps))
    for cx, by in zip(cols, bases):
        s.a(column(cx, by, COLH, 1 if cx < OX else -1))

    # trend line through the capitals
    pts = [(cx, by - COLH - 30) for cx, by in zip(cols, bases)]
    pl = ' '.join('%s,%s' % p for p in pts)
    s.a('<polyline points="%s" fill="none" stroke="%s" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" opacity=".5" filter="url(#bl)"/>' % (pl, GOLD))
    s.a('<polyline points="%s" fill="none" stroke="%s" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>' % (pl, GOLD_L))
    for i, (x, y) in enumerate(pts):
        if i < len(pts) - 1:
            s.a('<circle cx="%s" cy="%s" r="8.5" fill="#0A1228" stroke="%s" stroke-width="3.4"/>' % (x, y, GOLD_L))
    lx, ly = pts[-1]
    s.a('<circle cx="%s" cy="%s" r="32" fill="none" stroke="%s" stroke-opacity=".35" stroke-width="2"/>' % (lx, ly, GOLD_L))
    s.a('<circle cx="%s" cy="%s" r="20" fill="%s" fill-opacity=".25"/>' % (lx, ly, GOLD))
    s.a('<circle cx="%s" cy="%s" r="11" fill="%s" stroke="#FFF6DC" stroke-width="3"/>' % (lx, ly, GOLD))

    # vignette and a soft floor
    s.d(rad('vg', OX, 800, 900, [(0.55, '#050913', 0), (1, '#050913', .62)]))
    s.a('<rect width="%d" height="%d" fill="url(#vg)"/>' % (W, H))
    return s.render()

if __name__ == '__main__':
    open('hero.svg', 'w').write(build())
    print('hero.svg written')
