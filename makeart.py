#!/usr/bin/env python3
"""Draw Windfall's artwork and sounds, and write them as NewtonScript constants.

  makeart.py            writes art.newtonscript (and preview.png)

Pictures are SVG, rendered by ImageMagick, reduced to the MessagePad's 16 grays.
Sounds are synthesized here. Everything is original to this project.
"""
import math, os, subprocess, struct

HERE = os.path.dirname(os.path.abspath(__file__))

O = 'stroke="#000" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"'
# each piece is drawn in a 36 x 36 box
PIECES = [
 ('apple', f'''<path d="M18 11 C13 7 5 9 5 18 C5 26 11 32 15 32 C17 32 17 31 18 31 C19 31 19 32 21 32 C25 32 31 26 31 18 C31 9 23 7 18 11 Z" fill="#555" {O}/>
   <path d="M18 11 C18 8 17 6 15 4" fill="none" {O}/><path d="M19 8 C20 4 24 3 27 4 C26 8 22 9 19 8 Z" fill="#ccc" {O}/>
   <path d="M9 19 C9 15 11 13 13 13" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'''),
 ('pear', f'''<path d="M18 7 C14 7 13 11 13 14 C13 18 7 19 7 25 C7 30 12 33 18 33 C24 33 29 30 29 25 C29 19 23 18 23 14 C23 11 22 7 18 7 Z" fill="#ddd" {O}/>
   <path d="M18 7 C18 5 19 4 21 3" fill="none" {O}/><path d="M23 29 C26 27 26 25 25 22" fill="none" stroke="#888" stroke-width="2" stroke-linecap="round"/>
   <circle cx="14" cy="25" r="0.9" fill="#666"/><circle cx="18" cy="28" r="0.9" fill="#666"/><circle cx="17" cy="22" r="0.9" fill="#666"/>'''),
 ('cherries', f'''<path d="M11 21 C12 13 17 7 25 4 C24 11 25 16 26 20" fill="none" {O}/>
   <circle cx="11" cy="25" r="7" fill="#000"/><circle cx="26" cy="26" r="7" fill="#000"/>
   <circle cx="8.7" cy="22.7" r="1.9" fill="#fff"/><circle cx="23.7" cy="23.7" r="1.9" fill="#fff"/>'''),
 ('leaf', f'''<path d="M7 29 C3 16 13 5 31 5 C32 22 21 33 7 29 Z" fill="#aaa" {O}/>
   <path d="M4 32 L25 11 M12 24 L12 16 M12 24 L20 24 M17 19 L17 11 M17 19 L25 19" fill="none" {O}/>'''),
 ('acorn', f'''<path d="M8 16 C8 25 13 30 18 33 C23 30 28 25 28 16 Z" fill="#fff" {O}/>
   <path d="M5 16 C5 8 12 7 18 7 C24 7 31 8 31 16 C27 18 9 18 5 16 Z" fill="#333" {O}/><path d="M18 7 L18 3" fill="none" stroke="#000" stroke-width="2.6" stroke-linecap="round"/>
   <path d="M10 13 L13 10 M16 14 L20 10 M23 14 L26 11" stroke="#bbb" stroke-width="1.4"/><path d="M23 21 C22 25 21 27 19 29" fill="none" stroke="#999" stroke-width="1.8"/>'''),
 ('daisy', ''.join(f'<circle cx="{18 + 9.6 * math.sin(a * math.pi / 3):.2f}" cy="{18 - 9.6 * math.cos(a * math.pi / 3):.2f}" r="5.4" fill="#fff" {O}/>' for a in range(6))
   + f'<circle cx="18" cy="18" r="5.6" fill="#444" {O}/>'),
 ('mushroom', f'''<path d="M13 19 C14 25 13 29 11 32 L25 32 C23 29 22 25 23 19 Z" fill="#eee" {O}/>
   <path d="M3 20 C3 10 10 4 18 4 C26 4 33 10 33 20 C26 23 10 23 3 20 Z" fill="#888" {O}/>
   <circle cx="12" cy="12" r="2.8" fill="#fff"/><circle cx="21" cy="9.5" r="2.3" fill="#fff"/><circle cx="25" cy="16" r="2.6" fill="#fff"/><circle cx="16.5" cy="17.5" r="1.7" fill="#fff"/>'''),
]

def puff(r, gray):
    return ''.join(f'<circle cx="{18 + r * math.cos(a * math.pi / 4):.2f}" cy="{18 + r * math.sin(a * math.pi / 4):.2f}" r="{max(1, 4.6 - r / 4):.2f}" fill="{gray}"/>' for a in range(8))
PUFFS = [puff(6, '#333'), puff(11, '#777'), puff(15, '#bbb')]
def arrow(quarter):
    pts = [(-4, -13), (4, -13), (4, 0), (11, 0), (0, 13), (-11, 0), (-4, 0)]
    for _ in range(quarter):
        pts = [(-y, x) for x, y in pts]
    return '<path d="M%s Z" fill="#666" %s/>' % (' L'.join('%d %d' % (18 + x, 18 + y) for x, y in pts), O)
ARROWS = [arrow(q) for q in range(4)]          # down, left, up, right

def title():
    """The cover picture: an apple tree in the wind, 280 x 130."""
    s = '<path d="M0 116 C60 104 190 106 280 118 L280 130 L0 130 Z" fill="#bbb"/>'
    s += f'<path d="M66 114 C74 92 72 78 66 62 L84 62 C80 78 84 94 94 114 Z" fill="#666" {O}/>'
    for x, y, r, g in ((44, 50, 26, '#999'), (108, 48, 27, '#999'), (76, 30, 28, '#aaa'), (62, 58, 20, '#aaa'), (94, 60, 19, '#aaa')):
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{g}"/>'
    for y, x0, x1 in ((24, 128, 262), (52, 150, 274), (84, 122, 236)):
        s += f'<path d="M{x0} {y} C{x0+40} {y-12} {x0+70} {y+12} {x1} {y-4}" fill="none" stroke="#bbb" stroke-width="2" stroke-linecap="round"/>'
    for x, y, k, sc, rot in ((30, 36, 0, .5, 0), (66, 14, 0, .5, 0), (98, 38, 0, .5, 0), (62, 52, 0, .5, 0),
                             (134, 26, 3, .8, 20), (176, 50, 2, .9, 20), (226, 8, 3, .75, -50), (232, 70, 4, .95, -25),
                             (128, 88, 1, .8, 80), (186, 100, 0, .75, 10), (20, 98, 6, .75, 0)):
        s += f'<g transform="translate({x} {y}) scale({sc}) translate(18 18) rotate({rot}) translate(-18 -18)">{PIECES[k][1]}</g>'
    return s

def render(body, w, h, vw, vh):
    """Rendered 6x and averaged down; returns rows of 0 (white) .. 15 (black)."""
    k = 6
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*k}" height="{h*k}" viewBox="0 0 {vw} {vh}">'
           f'<rect width="{vw}" height="{vh}" fill="#fff"/>{body}</svg>')
    raw = subprocess.run(['magick', 'svg:-', '-resize', f'{w*k}x{h*k}!', '-filter', 'box', '-resize', f'{w}x{h}!',
                          '-colorspace', 'gray', '-depth', '8', 'gray:-'], input=svg.encode(), stdout=subprocess.PIPE, check=True).stdout
    assert len(raw) == w * h, (len(raw), w, h)
    return [[15 - round(raw[y * w + x] / 17) for x in range(w)] for y in range(h)]

def pixmap(rows):
    h, w = len(rows), len(rows[0])
    rb = (w * 4 + 31) // 32 * 4
    out = struct.pack('>IHHhhhhIHHI', 28, rb, 0, 0, 0, h, w, 0x80001004, 72, 72, 0)
    for r in rows:
        r = r + [0] * (rb * 2 - w)
        out += bytes(r[i] << 4 | r[i + 1] for i in range(0, rb * 2, 2))
    return out

RATE = 11013
def tone(freqs, dur, decay, gain=0.8):
    out = bytearray()
    n = int(RATE * dur)
    for i in range(n):
        t = i / RATE
        v = sum(math.sin(2 * math.pi * f * t) + .3 * math.sin(4 * math.pi * f * t) for f in freqs) / (1.3 * len(freqs))
        v *= math.exp(-t * decay) * min(1, i / 30) * min(1, (n - i) / 60) * gain
        out.append(128 + int(v * 127))
    return bytes(out)
def whoosh(dur):
    out, seed, y = bytearray(), 12345, 0.0
    n = int(RATE * dur)
    for i in range(n):
        seed = (seed * 1103515245 + 12345) & 0x7fffffff
        e = math.sin(math.pi * i / n)
        y += (.08 + .35 * e) * ((seed / 0x3fffffff - 1) - y)
        out.append(128 + int(max(-1, min(1, y * 1.6 * e)) * 127))
    return bytes(out)
SOUNDS = [('Pop%d' % i, tone([f], .16, 18)) for i, f in enumerate((523, 587, 659, 784, 880))]
SOUNDS += [('No', tone([165], .14, 14)), ('Gust', whoosh(.5)),
           ('Win', tone([523], .13, 8) + tone([659], .13, 8) + tone([784, 1047], .4, 6)),
           ('Lose', tone([392], .18, 6) + tone([330], .18, 6) + tone([262], .45, 5))]

def chunks(b):
    h = b.hex().upper()
    return ',\n\t'.join('"%s"' % h[i:i + 120] for i in range(0, len(h), 120))

def main():
    out = ['// Generated by makeart.py: do not edit.\n']
    sheet = []
    def picture(rows):
        h, w = len(rows), len(rows[0])
        return "MakePicture(%d, %d, [\n\t%s])" % (w, h, chunks(pixmap(rows)))
    def group(name, bodies, size):
        rs = [render(b, size, size, 36, 36) for b in bodies]
        sheet.append([sum((r[y] for r in rs), []) for y in range(size)])
        out.append("DefConst('%s, [\n%s]);\n" % (name, ',\n'.join(picture(r) for r in rs)))
    tiles = [p[1] for p in PIECES]
    for size in (36, 32):
        group('kTiles%d' % size, tiles, size)
        group('kPuffs%d' % size, PUFFS, size)
    group('kMinis', tiles, 24)
    group('kArrows', ARROWS, 24)
    cover = render(title(), 280, 130, 280, 130)
    sheet.append(cover)
    out.append("DefConst('kCover, %s);\n" % picture(cover))
    for name, data in SOUNDS:
        out.append("DefConst('kSound%s, MakeSound([\n\t%s]));\n" % (name, chunks(data)))
    open(os.path.join(HERE, 'art.newtonscript'), 'w').write('\n'.join(out))
    w = max(len(s[0]) for s in sheet)
    pix = b''.join(bytes(255 - 17 * v for v in r + [0] * (w - len(r))) for s in sheet for r in s)
    subprocess.run(['magick', '-size', f'{w}x{len(pix)//w}', '-depth', '8', 'gray:-', '-scale', '300%',
                    os.path.join(HERE, 'preview.png')], input=pix, check=True)

if __name__ == '__main__':
    main()
