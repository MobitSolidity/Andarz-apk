"""Emblem of the constitution card: a coin with a pearled rim, a rosette of Persepolis and a radial chart inside it."""
from common import *

W = H = 1024
C = 512

def build():
    s = Svg(W, H)
    rnd = random.Random(5)
    s.d(rad('bg', C, C, 720, [(0, '#173A5C'), (0.55, '#0D2038'), (1, '#070F1C')]))
    s.d(lin('gold', 0, 0, W, H, [(0, '#FFE6AA'), (0.5, '#F3B63F'), (1, '#B8741A')]))
    s.d(rad('petal', 0.5, 0.5, 0.75, [(0, '#FFE6AA'), (0.6, '#F3B63F'), (1, '#C98A25')], 'objectBoundingBox'))
    s.d(rad('core', C, C, 330, [(0, '#1B6B73', .95), (0.7, '#0E2A44', .95), (1, '#0B1C34', .95)]))
    s.a('<rect width="%d" height="%d" fill="url(#bg)"/>' % (W, H))
    # faint rings and a field of dots in the corners (arch window shows only the middle)
    for r, o in [(500, .08), (560, .06), (640, .05)]:
        s.a('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-opacity="%s" stroke-width="2"/>' % (C, C, r, GOLD_L, o))
    # coin rim, pearls, inner line
    s.a('<circle cx="%s" cy="%s" r="448" fill="url(#core)"/>' % (C, C))
    s.a('<circle cx="%s" cy="%s" r="445" fill="none" stroke="url(#gold)" stroke-width="16"/>' % (C, C))
    beads = []
    for k in range(72):
        th = 2 * math.pi * k / 72
        beads.append('<circle cx="%.1f" cy="%.1f" r="9.5"/>' % (C + 414 * math.cos(th), C + 414 * math.sin(th)))
    s.a('<g fill="%s" fill-opacity=".9">%s</g>' % (GOLD_L, ''.join(beads)))
    s.a('<circle cx="%s" cy="%s" r="384" fill="none" stroke="%s" stroke-opacity=".55" stroke-width="3"/>' % (C, C, GOLD))
    # twelve gold petals
    for k in range(12):
        s.a('<g transform="translate(%s,%s) rotate(%d)"><path d="%s" fill="url(#petal)" stroke="#0A1228" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M%s,0 L%s,0" stroke="#0A1228" stroke-opacity=".45" stroke-width="4" stroke-linecap="round"/></g>' % (
                C, C, k * 30 - 90, rosette_petal(232, 376, 118), 262, 340))
    s.a('<circle cx="%s" cy="%s" r="236" fill="#0A1A30" stroke="%s" stroke-width="5"/>' % (C, C, GOLD))
    # radial bars: the data inside the rosette, rising clockwise from twelve o'clock
    n = 24
    prev = 0
    bars = []
    for i in range(n):
        L = 46 + 92 * (i / (n - 1.0)) + rnd.uniform(-16, 16)
        L = min(L, 134)
        col = TEAL if (L >= prev or i == 0) else CORAL
        prev = L
        th = math.radians(i * 15 - 90)
        r0, r1 = 86, 86 + L
        bars.append('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="22" stroke-linecap="round"/>' % (
            C + r0 * math.cos(th), C + r0 * math.sin(th), C + r1 * math.cos(th), C + r1 * math.sin(th), col))
    s.a(''.join(bars))
    s.a('<circle cx="%s" cy="%s" r="64" fill="url(#gold)" stroke="#0A1228" stroke-width="5"/>' % (C, C))
    s.a('<circle cx="%s" cy="%s" r="40" fill="none" stroke="#0A1228" stroke-opacity=".55" stroke-width="4"/>' % (C, C))
    s.a('<circle cx="%s" cy="%s" r="16" fill="#0A1228" fill-opacity=".75"/>' % (C, C))
    return s.render()

if __name__ == '__main__':
    open('emblem.svg', 'w').write(build())
    print('emblem.svg written')
