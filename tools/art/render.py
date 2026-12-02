"""Render an SVG made by hero.py, frieze.py or emblem.py to PNG with Chromium (Playwright) and save it as WebP.

    python3 hero.py && python3 render.py hero 1170 1500
    python3 frieze.py && python3 render.py frieze 1800 300
    python3 emblem.py && python3 render.py emblem 1024 1024

The WebP gets a little noise (sigma 0.9) so that the dark gradients do not band on OLED screens.
"""
import os
import sys

from PIL import Image
from playwright.sync_api import sync_playwright


def render(svg_path, png_path, w, h, scale=1):
    svg = open(svg_path).read()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=scale)
        pg.set_content('<html><body style="margin:0;background:#000">%s</body></html>' % svg)
        pg.screenshot(path=png_path, clip={'x': 0, 'y': 0, 'width': w, 'height': h})
        b.close()


def export(png_path, webp_path, quality=90):
    im = Image.open(png_path).convert('RGB')
    try:
        import numpy as np
        a = np.asarray(im).astype(np.float32)
        a += np.random.default_rng(7).normal(0, 0.9, a.shape)
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    except ImportError:
        pass
    im.save(webp_path, 'WEBP', quality=quality, method=6)
    return im.size


if __name__ == '__main__':
    name, w, h = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    render(name + '.svg', name + '.png', w, h)
    size = export(name + '.png', name + '.webp', int(os.environ.get('Q', '90')))
    print(name, size, os.path.getsize(name + '.webp'), 'bytes')
