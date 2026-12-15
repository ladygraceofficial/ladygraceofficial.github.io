#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Draws the placeholder hoodie mockups for the ZiA product cards.

One transparent PNG per colourway, in the site's flat style. These are
stand-ins: when real photos arrive, point the product's `images` list in
products.js at the photos and these files stop being used.

  python3 build-mockups.py
"""
import math
import os

import cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, S = 1000, 1150, 2
F_BLACK = os.path.join(ROOT, 'fonts/cairo-3.ttf')

COLORWAYS = {
    'black': dict(base='#1b1f26', shade='#101318', deep='#07090c', rim='#333a45',
                  mark='#ffffff', cord='#c9d2dc'),
    'navy': dict(base='#25394e', shade='#182739', deep='#0d1723', rim='#3d5a79',
                 mark='#ffffff', cord='#c9d2dc'),
    'grey': dict(base='#9aa4ae', shade='#848f9a', deep='#6c7681', rim='#b8c0c8',
                 mark='#142b45', cord='#ffffff'),
    'pink': dict(base='#e8a3b8', shade='#d98ba3', deep='#bd7288', rim='#f4c3d0',
                 mark='#142b45', cord='#ffffff'),
}


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def mix(h1, h2, t):
    a, b = rgb(h1), rgb(h2)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def rr(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def fabric(ctx, c, x0, y0, x1, y1, light=0.18, dark=0.30):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgb(0, *mix(c['base'], '#ffffff', light))
    g.add_color_stop_rgb(0.42, *rgb(c['base']))
    g.add_color_stop_rgb(1, *mix(c['base'], c['deep'], dark))
    ctx.set_source(g)


def draw(name, c):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * S, H * S)
    ctx = cairo.Context(surf)
    ctx.scale(S, S)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)

    # sleeves, tucked under the shoulders and swinging out, behind the body
    for side in (-1, 1):
        ctx.save()
        ctx.translate(500 + side * 240, 424)
        ctx.rotate(-side * 0.20)
        fabric(ctx, c, -55, 0, 55, 430, 0.10, 0.34)
        rr(ctx, -55, -38, 110, 468, 46)
        ctx.fill()
        ctx.set_source_rgb(*rgb(c['shade']))
        rr(ctx, -55, 388, 110, 48, 24)
        ctx.fill()
        ctx.restore()

    # body: sloped shoulders, straight sides, ribbed hem
    fabric(ctx, c, 260, 300, 740, 892, 0.22, 0.28)
    ctx.move_to(268, 366)
    ctx.curve_to(272, 322, 312, 302, 366, 298)
    ctx.line_to(634, 298)
    ctx.curve_to(688, 302, 728, 322, 732, 366)
    ctx.line_to(742, 852)
    ctx.curve_to(742, 878, 728, 892, 704, 892)
    ctx.line_to(296, 892)
    ctx.curve_to(272, 892, 258, 878, 258, 852)
    ctx.close_path()
    ctx.fill_preserve()
    g = cairo.LinearGradient(500, 300, 500, 892)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.05)
    g.add_color_stop_rgba(0.45, 1, 1, 1, 0.02)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.06)
    ctx.set_source(g)
    ctx.fill()
    ctx.new_path()

    # ribbed hem
    ctx.set_source_rgba(*rgb(c['shade']), 0.85)
    rr(ctx, 260, 838, 480, 50, 24)
    ctx.fill()

    # hood: wide shallow dome, then its darker opening
    ctx.save()
    fabric(ctx, c, 330, 226, 670, 356, 0.24, 0.16)
    ctx.move_to(330, 340)
    ctx.curve_to(332, 268, 396, 226, 500, 226)
    ctx.curve_to(604, 226, 668, 268, 670, 340)
    ctx.curve_to(612, 392, 388, 392, 330, 340)
    ctx.close_path()
    ctx.fill()
    ctx.set_source_rgb(*mix(c['base'], c['deep'], 0.62))
    ctx.move_to(384, 338)
    ctx.curve_to(386, 296, 430, 266, 500, 266)
    ctx.curve_to(570, 266, 614, 296, 616, 338)
    ctx.curve_to(566, 372, 434, 372, 384, 338)
    ctx.close_path()
    ctx.fill()
    ctx.set_source_rgba(*rgb(c['rim']), 0.32)
    ctx.set_line_width(3)
    ctx.move_to(334, 318)
    ctx.curve_to(340, 256, 400, 220, 500, 220)
    ctx.curve_to(600, 220, 660, 256, 666, 318)
    ctx.stroke()
    ctx.restore()

    # kangaroo pocket
    ctx.set_source_rgba(*rgb(c['shade']), 0.38)
    ctx.new_sub_path()
    ctx.move_to(362, 700)
    ctx.line_to(638, 700)
    ctx.line_to(652, 826)
    ctx.curve_to(652, 842, 638, 852, 622, 852)
    ctx.line_to(378, 852)
    ctx.curve_to(362, 852, 348, 842, 348, 826)
    ctx.close_path()
    ctx.fill()
    ctx.set_source_rgba(*rgb(c['rim']), 0.35)
    ctx.set_line_width(3)
    ctx.move_to(364, 702)
    ctx.line_to(636, 702)
    ctx.stroke()

    # drawstrings
    ctx.set_source_rgb(*rgb(c['cord']))
    ctx.set_line_width(7)
    for x0, x1 in ((476, 466), (524, 534)):
        ctx.move_to(x0, 378)
        ctx.curve_to(x0, 424, x1, 434, x1, 486)
        ctx.stroke()
        ctx.new_sub_path()
        ctx.arc(x1, 494, 8, 0, 2 * math.pi)
        ctx.fill()

    surf.write_to_png('/tmp/_hoodie_%s_raw.png' % name)

    # soft shadow + chest mark, both with PIL
    img = Image.open('/tmp/_hoodie_%s_raw.png' % name).convert('RGBA')
    shadow = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).ellipse(
        [(500 - 290) * S, (906 - 40) * S, (500 + 280) * S, (906 + 40) * S],
        fill=(16, 40, 66, 70))
    shadow = shadow.filter(ImageFilter.GaussianBlur(26 * S))
    img = Image.alpha_composite(shadow, img)

    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f = ImageFont.truetype(F_BLACK, 78 * S)
    tw = d.textlength('ZiA', font=f)
    d.text(((W * S - tw) / 2, 540 * S), 'ZiA', font=f,
           fill=tuple(int(v * 255) for v in rgb(c['mark'])) + (232,))
    img = Image.alpha_composite(img, layer)
    img = img.resize((W, H), Image.LANCZOS)
    out = os.path.join(ROOT, 'images', 'hoodie-%s.png' % name)
    img.save(out, 'PNG', optimize=True)
    return out


def main():
    os.makedirs(os.path.join(ROOT, 'images'), exist_ok=True)
    for name, c in COLORWAYS.items():
        print('wrote', os.path.relpath(draw(name, c), ROOT))


if __name__ == '__main__':
    main()
