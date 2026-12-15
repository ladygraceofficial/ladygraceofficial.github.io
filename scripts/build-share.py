#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the WhatsApp/social share previews for the ZiA store.

Outputs:
  share/zia-cover.jpg         site cover (used by index.html og:image)
  share/product-<id>.jpg      1200x630 card per product
  product/<id>/index.html     small page carrying the OG tags, then redirects to
                              the site's product view (/#product-<id>)

Run from the repo root:
  node scripts/build-share.js && python3 scripts/build-share.py
"""
import io, json, os, re

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://zia-store.github.io/zia-store/'
W, H = 1200, 630

F_REG = os.path.join(ROOT, 'fonts/cairo-1.ttf')
F_BOLD = os.path.join(ROOT, 'fonts/cairo-2.ttf')
F_BLACK = os.path.join(ROOT, 'fonts/cairo-3.ttf')

NAVY = (20, 43, 69)
INK = (23, 35, 49)
BLUE = (49, 95, 145)
MUTED = (96, 121, 149)
LINE = (219, 231, 242)
PANEL = (247, 251, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def background():
    img = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / float(H - 1)
        c = (int(255 - 20 * t), int(255 - 11 * t), int(255 - 3 * t))
        d.line([(0, y), (W, y)], fill=c)
    # soft light-blue glow behind the panel
    glow = Image.new('L', (W, H), 0)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-180, -120, 760, 720], fill=110)
    tint = Image.new('RGB', (W, H), (226, 240, 252))
    img = Image.composite(tint, img, glow)
    return img


def tracked(d, right_x, y, text, f, fill, tracking):
    """Right-aligned text with letter spacing."""
    x = right_x
    for ch in reversed(text):
        d.text((x, y), ch, font=f, fill=fill, anchor='ra')
        x -= d.textlength(ch, font=f) + tracking
    return x


def wordmark(d, right_x, top, size=118, letter='ZiA'):
    f = font(F_BLACK, size)
    a = font(F_BLACK, size)
    d.text((right_x, top), 'A', font=a, fill=BLUE, anchor='ra')
    shift = d.textlength('A', font=a) + size * 0.02
    d.text((right_x - shift, top), 'Zi', font=f, fill=NAVY, anchor='ra')
    return right_x - shift - d.textlength('Zi', font=f)


def panel(img, box=(36, 40, 556, 590), radius=30):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=radius, fill=PANEL, outline=(220, 232, 244), width=2)


def place_photo(img, path, box=(60, 64, 532, 566)):
    x0, y0, x1, y1 = box
    src = Image.open(path).convert('RGB')
    bw, bh = x1 - x0, y1 - y0
    r = min(bw / float(src.width), bh / float(src.height))
    nw, nh = max(1, int(src.width * r)), max(1, int(src.height * r))
    src = src.resize((nw, nh), Image.LANCZOS)
    ox, oy = x0 + (bw - nw) // 2, y0 + (bh - nh) // 2
    mask = Image.new('L', (nw, nh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, nw - 1, nh - 1], radius=18, fill=255)
    img.paste(src, (ox, oy), mask)


def tracked_center(d, cx, y, text, f, fill, tracking):
    """Centred text with letter spacing."""
    widths = [d.textlength(ch, font=f) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2.0
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=f, fill=fill, anchor='la')
        x += w + tracking


def brand_emblem(img, cx=296, cy=300):
    """The circular ZiA mark the site's hero uses, for products with no photos."""
    d = ImageDraw.Draw(img)
    r = 168
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=(216, 227, 239), width=2)
    d.ellipse([cx - r + 22, cy - r + 22, cx + r - 22, cy + r - 22], outline=(203, 217, 232), width=1)
    fz = font(F_BLACK, 104)
    wzi = d.textlength('Zi', font=fz)
    wa = d.textlength('A', font=fz)
    x = cx - (wzi + wa) / 2.0
    base = cy + 30
    d.text((x, base), 'Zi', font=fz, fill=NAVY, anchor='ls')
    d.text((x + wzi, base), 'A', font=fz, fill=BLUE, anchor='ls')
    tracked_center(d, cx, base + 24, 'PREMIUM HOODIES', font(F_BOLD, 14), MUTED, 4)


def card(product=None, cover=False, out=None):
    img = background()
    panel(img)
    if cover:
        brand_emblem(img)
        d = ImageDraw.Draw(img)
        right = 1164
        wordmark(d=d, right_x=right, top=104)
        d.line([(690, 266), (right, 266)], fill=LINE, width=2)
        tracked(d, right, 280, 'PREMIUM HOODIES', font(F_BOLD, 22), MUTED, 6)
        d.text((right, 340), 'هوديز ZiA', font=font(F_BOLD, 48), fill=INK, anchor='ra')
        d.text((right, 418), 'أسلوبك يبدأ من هنا', font=font(F_REG, 30), fill=MUTED, anchor='ra')
        d.rounded_rectangle([right - 200, 504, right, 556], radius=10, fill=BLUE)
        d.text((right - 100, 530), 'اطلب أونلاين', font=font(F_BOLD, 24), fill=(255, 255, 255), anchor='mm')
    else:
        photos = [p for p in (product.get('images') or []) if p]
        used = None
        for rel in photos:
            full = os.path.join(ROOT, rel)
            if os.path.exists(full):
                used = full
                break
        if used:
            place_photo(img, used)
        else:
            brand_emblem(img)
        d = ImageDraw.Draw(img)
        right = 1164
        wordmark(d=d, right_x=right, top=104)
        d.line([(690, 266), (right, 266)], fill=LINE, width=2)
        tracked(d, right, 280, 'PREMIUM HOODIES', font(F_BOLD, 22), MUTED, 6)
        name = product.get('name') or 'ZiA Hoodie'
        fname = font(F_BOLD, 54)
        # shrink the name if it is long
        while d.textlength(name, font=fname) > 500 and fname.size > 32:
            fname = font(F_BOLD, fname.size - 2)
        d.text((right, 336), name, font=fname, fill=INK, anchor='ra')
        d.text((right, 424), '%d جنيه' % int(product.get('price') or 0), font=font(F_BOLD, 40), fill=BLUE, anchor='ra')
        d.rounded_rectangle([right - 200, 504, right, 556], radius=10, fill=BLUE)
        d.text((right - 100, 530), 'شوف المنتج', font=font(F_BOLD, 24), fill=(255, 255, 255), anchor='mm')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, 'JPEG', quality=88, optimize=True, progressive=True)
    return out


def page(product, out):
    pid = product['id']
    name = product.get('name') or 'ZiA Hoodie'
    price = int(product.get('price') or 0)
    desc = product.get('desc') or 'هودي ZiA بتصميم عصري وخامة مريحة.'
    url = '%sproduct/%d/' % (SITE, pid)
    img_url = '%sshare/product-%d.jpg' % (SITE, pid)
    target = '../../#product-%d' % pid
    title = '%s - %d جنيه | ZiA' % (name, price)
    html = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(target_canonical)s">
<meta property="og:type" content="product">
<meta property="og:site_name" content="ZiA">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s - %(price)d جنيه. الدفع عند الاستلام والتوصيل لكل المحافظات.">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="%(img)s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(name)s">
<meta property="og:locale" content="ar_EG">
<meta property="product:price:amount" content="%(price)d">
<meta property="product:price:currency" content="EGP">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:image" content="%(img)s">
<meta http-equiv="refresh" content="1;url=%(target)s">
<script>location.replace(%(target_js)s)</script>
</head>
<body style="margin:0;font-family:Arial,Tahoma,sans-serif;background:#fff;color:#172331">
<div style="max-width:560px;margin:60px auto;padding:0 20px;text-align:center">
  <div style="font-size:34px;font-weight:900;direction:ltr;letter-spacing:-2px">Zi<span style="color:#315f91">A</span></div>
  <h1 style="font-size:22px;margin:18px 0 6px">%(name)s</h1>
  <p style="color:#315f91;font-weight:bold;margin:0 0 6px">%(price)d جنيه</p>
  <p style="color:#68798a;font-size:14px">%(desc)s</p>
  <p><a href="%(target)s" style="display:inline-block;background:#315f91;color:#fff;text-decoration:none;padding:12px 22px;border-radius:10px;font-weight:bold">افتح المنتج في الموقع</a></p>
</div>
</body>
</html>
''' % dict(title=title, desc=desc, price=price, name=name, url=url, img=img_url,
           target=target, target_js=json.dumps(target),
           target_canonical=SITE + '#product-%d' % pid)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    io.open(out, 'w', encoding='utf-8').write(html)
    return out


def main():
    with io.open(os.path.join(ROOT, 'scripts/products.json'), encoding='utf-8') as f:
        products = json.load(f)
    made = [card(cover=True, out=os.path.join(ROOT, 'share/zia-cover.jpg'))]
    for p in products:
        made.append(card(product=p, out=os.path.join(ROOT, 'share/product-%d.jpg' % p['id'])))
        made.append(page(p, os.path.join(ROOT, 'product/%d/index.html' % p['id'])))
    for m in made:
        print('wrote', os.path.relpath(m, ROOT))


if __name__ == '__main__':
    main()
