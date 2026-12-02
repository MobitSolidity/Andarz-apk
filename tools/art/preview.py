"""Simulate the welcome window: the picture cropped (Crop, bottom aligned) to arch windows of several sizes with
the alef mark laid on the sun exactly as DawnWindow in OnboardingScreen.kt does it.

    python3 preview.py hero.webp preview.png
"""
import os
import sys

from playwright.sync_api import sync_playwright

ART_W, ART_H, DISK_Y, MARK_PX, MARK_TOP_MIN = 1170.0, 1500.0, 850.0, 272.0, 14.0
img = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'hero.webp')
out = sys.argv[2] if len(sys.argv) > 2 else 'preview.png'
sizes = [(344, 269), (344, 336), (396, 384), (344, 200)]      # window width and height in dp

s = 30 / 28.0
dy = (80 - 74 * s) / 2
X = lambda v: (v - 40) * s
Y = lambda v: (v - 18) * s + dy
MARK = ('<svg viewBox="0 0 30 80" width="%%.2f" height="%%.2f"><polygon points="%.3f,%.3f %.3f,%.3f %.3f,%.3f %.3f,%.3f" '
        'fill="#35D6C4" stroke="#35D6C4" stroke-width="%.3f" stroke-linejoin="round"/>'
        '<rect x="%.3f" y="%.3f" width="%.3f" height="%.3f" rx="%.3f" fill="#F3B63F"/></svg>') % (
    X(50.5), Y(24), X(57.5), Y(24), X(55.5), Y(76), X(52.5), Y(76), 3 * s, X(46), Y(82), 16 * s, 4 * s, 2 * s)

wins = []
for (w, h) in sizes:
    scale = max(w / ART_W, h / ART_H)                  # dp per pixel of the picture
    mark_h = MARK_PX * scale
    mark_w = mark_h * 30 / 80
    top = max(h - (ART_H - DISK_Y) * scale - mark_h / 2, MARK_TOP_MIN)
    wins.append(
        '<div style="margin:0 18px"><div style="color:#9ab;font:12px sans-serif;margin-bottom:4px">%dx%d mark=%.0f</div>'
        '<div style="position:relative;width:%dpx;height:%dpx;border-radius:%dpx %dpx 28px 28px;overflow:hidden;'
        'background:#070D18 url(file://%s) center bottom/cover no-repeat;box-shadow:0 0 0 1px rgba(53,214,196,.5)">'
        '<div style="position:absolute;left:%.2fpx;top:%.2fpx">%s</div></div></div>' % (
            w, h, mark_h, w, h, w // 2, w // 2, img, (w - mark_w) / 2, top, MARK % (mark_w, mark_h)))

html = '<html><body style="margin:0;background:#10151d;display:flex;align-items:flex-start;padding:20px">%s</body></html>' % ''.join(wins)
open('preview.html', 'w').write(html)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1700, 'height': 470})
    pg.goto('file://' + os.path.abspath('preview.html'))
    pg.wait_for_timeout(500)
    pg.screenshot(path=out)
    b.close()
print('ok')
