#!/usr/bin/env python3
"""Builds print/navy.pdf and print/maroon.pdf, the files behind the website's "Print to PDF" button.

Starts from navy.svg / maroon.svg (never changed here) and people.js. Anyone with a "fix"
(a relative's correction) is redrawn with the same rules the website uses (linesFor and drawP
in index.html). People who gained photos or documents get their gold dot; anyone without any loses it.
Needs rsvg-convert, fonttools and Pillow.  Usage: python3 print/build-pdfs.py [people.js] [output folder]
"""
import json, os, re, subprocess, sys, tempfile
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = TTFont(os.path.join(HERE, 'Lora-Variable.ttf'))
CMAP, HMTX, GS = FONT.getBestCmap(), FONT['hmtx'], FONT.getGlyphSet()
SKINS = {'navy': dict(b='#FBF1DF', m='#D6CDBD', mk='#E0BD80', gd='#ffc24d'),
         'maroon': dict(b='#fff3de', m='#ddcdbc', mk='#e9b67e', gd='#ffc24d')}
USE = re.compile(r'<use xlink:href="#glyph-[\d-]+" x="([\d.-]+)" y="([\d.-]+)"/>\n?')
MARK = re.compile(r'<path(?: transform="translate\(0, ?(-?[\d.]+)\)")? fill-rule="evenodd"[^>]* d="([^"]*)"/>\n?')
RING = re.compile(r'<path fill="none" stroke-width="0\.7"[^>]* d="([^"]*)"[^>]*/>\n?')

SHIFT = {117: -27.25}   # Jared Maloney sits further left in the print design than on the website

def tw(t, size): return sum(HMTX[CMAP.get(ord(c), '.notdef')][0] for c in t) * size / 1000
def cap(n):
    w = n.split()
    return ' '.join(w[:-1] + [w[-1].upper()]) if len(w) > 1 else n.strip()
def date_line(f):
    b, d = f.get('born') or '', f.get('died') or ''
    if b and d: return b + '–' + d
    if b: return b if b.lower().startswith('due ') else 'b. ' + b
    return 'd. ' + d if d else ''
def lines_for(p):
    f = p.get('fix')
    if not f or 'name' not in f: return p['L']
    nm = cap(f['name'] or p['name']); out = []
    if tw(nm, 10) > 100 and ' ' in nm:
        a, b = nm.rsplit(' ', 1); out += [[a, 0, 10, 0], [b, 0, 10, 0]]
    else: out.append([nm, 0, 10, 0])
    if date_line(f): out.append([date_line(f), 0, 8.1, 0])
    if f.get('bplace'): out.append(['b. ' + f['bplace'], 0, 8.1, 1])
    if f.get('dplace'): out.append(['d. ' + f['dplace'], 0, 8.1, 1])
    y = 0
    for i, l in enumerate(out):
        if i: y += 11 if l[2] > 9 else 10.37 if out[i-1][2] > 9 else 9.6
        l[1] = y
    sh = -0.5 - (out[0][1] - 7 + y) / 2
    for l in out: l[1] = round(l[1] + sh, 2)
    return out
def outline(t, size, cx, y):
    x, k, d = cx - tw(t, size) / 2, size / 1000, []
    for c in t:
        g = CMAP.get(ord(c), '.notdef'); pen = SVGPathPen(GS, lambda v: f'{v:.3f}'.rstrip('0').rstrip('.'))
        GS[g].draw(TransformPen(pen, (k, 0, 0, -k, x, y))); d.append(pen.getCommands()); x += HMTX[g][0] * k
    return ' '.join(d)
def center(d, dy=0, flip=False):
    n = [float(v) for v in re.findall(r'-?[\d.]+', d)]; xs, ys = n[::2], n[1::2]
    y = (min(ys) + max(ys)) / 2
    return (min(xs) + max(xs)) / 2, (1152 - y if flip else y) + dy

class Base:
    """Finds each original person's letters and markers in a print SVG."""
    def __init__(s, svg):
        s.svg = svg
        s.uses = [(m.span(), float(m[1]), float(m[2])) for m in USE.finditer(svg)]
        s.marks = [(m.span(), *center(m[2], float(m[1] or 0))) for m in MARK.finditer(svg)]
        s.marks += [(m.span(), *center(m[1], 0, True)) for m in RING.finditer(svg)]
    def letters(s, p):
        r = []
        for t, dy, size, _ in p['L']:
            h, y = tw(t, size) / 2, p['cy'] + dy
            r.append([u[0] for u in s.uses if abs(u[2] - y) < .6 and p['cx'] - h - 1 < u[1] < p['cx'] + h + .5])
        return r
    def marker(s, p, side):
        t, dy, size, _ = p['L'][0]
        x, y = p['cx'] + side * (tw(t, size) / 2 + 4), p['cy'] + dy - 3.1
        return [m[0] for m in s.marks if abs(m[1] - x) < 1.5 and abs(m[2] - y) < 1.5]

def build(skin, people, out):
    base, C = Base(open(os.path.join(HERE, skin + '.svg'), encoding='utf-8').read()), SKINS[skin]
    cut, add, notes = [], [], []
    people = [dict(p, cx=p['cx'] + SHIFT.get(p['id'], 0)) for p in people]
    with tempfile.TemporaryDirectory() as t:
        png = os.path.join(t, 'a.png')
        subprocess.run(['rsvg-convert', '-w', '1728', os.path.join(HERE, skin + '.svg'), '-o', png], check=True)
        im = Image.open(png).convert('RGB')
        for p in people:
            cx, cy = p['cx'], p['cy']
            dot = lambda x, y: f'<circle cx="{x:.3f}" cy="{y:.3f}" r="1.55" fill="{C["gd"]}"/>'
            if not (p.get('fix') and 'name' in p['fix']) and not p.get('added'):
                if p['docs'] and not base.marker(p, 1):
                    l = p['L'][0]; add.append(dot(cx + tw(l[0], l[2]) / 2 + 4, cy + l[1] - 3.1)); notes.append(f'{p["name"]}: gold dot added')
                elif not p['docs'] and base.marker(p, 1):
                    cut += base.marker(p, 1); notes.append(f'{p["name"]}: gold dot removed')
                continue
            found = [] if p.get('added') else base.letters(p)   # people added later are not in the original print files
            for l, f in zip(p['L'], found):
                if len(f) != len(l[0]): sys.exit(f'STOP: {skin}: {p["name"]}: line "{l[0]}" does not match the print file ({len(f)} letters found). PDFs not changed.')
            if not p.get('added'): cut += [x for f in found for x in f] + base.marker(p, -1) + base.marker(p, 1)
            L = lines_for(p); hw = max(tw(l[0], l[2]) for l in L) / 2
            box = im.crop((int(cx - hw), int(cy + L[0][1] - 8), int(cx + hw), int(cy + L[-1][1] + 3)))
            bg = '#%02x%02x%02x' % max(box.getcolors(1 << 24))[1]
            for l in L:      # break the connector line (it runs at cy) around the text, 3 pt clear as in the design
                if l[1] - .75 * l[2] < 0 < l[1] + 1.5:
                    w = tw(l[0], l[2]) / 2 + 3; add.append(f'<rect x="{cx-w:.3f}" y="{cy-.6:.3f}" width="{2*w:.3f}" height="1.2" fill="{bg}"/>')
            for l in L:
                miss = [c for c in l[0] if ord(c) not in CMAP]
                if miss: notes.append(f'{p["name"]}: cannot draw {"".join(miss)}')
                d = outline(l[0], l[2], cx, cy + l[1])
                add.append(f'<path d="{d}" fill="{bg}" stroke="{bg}" stroke-width="2.4" stroke-linejoin="round"/><path d="{d}" fill="{C["m" if l[3] else "b"]}"/>')
            w, y = tw(L[0][0], L[0][2]) / 2, cy + L[0][1] - 3.1; x = cx - w
            if p['st'] == 'c': add.append(f'<path fill="{C["mk"]}" d="M{x-4:.3f} {y-1.98:.3f}l1.98 1.98l-1.98 1.98l-1.98-1.98z"/>')
            elif p['st'] == 'p': add.append(f'<circle fill="none" stroke="{C["mk"]}" stroke-width=".7" cx="{x-4:.3f}" cy="{y:.3f}" r="1.55"/>')
            elif p['st'] == 'a': add.append(f'<rect fill="{C["mk"]}" x="{x-5.6:.3f}" y="{y-1.6:.3f}" width="3.2" height="3.2"/>')
            if p['docs']: add.append(dot(cx + w + 4, y))
            notes.append(p['name'] + (': added relative' if p.get('added') else ': redrawn from correction'))
        s = base.svg
        for a, b in sorted(set(cut), reverse=True): s = s[:a] + s[b:]
        i = s.rindex('</svg>'); s = s[:i] + '\n'.join(add) + '\n' + s[i:]
        tmp = os.path.join(t, 'o.svg'); open(tmp, 'w', encoding='utf-8').write(s)
        pdf = os.path.join(t, 'o.pdf')
        subprocess.run(['rsvg-convert', '-f', 'pdf', '--dpi-x', '72', '--dpi-y', '72', tmp, '-o', pdf], check=True)
        return open(pdf, 'rb').read(), notes

if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'people.js')
    out = sys.argv[2] if len(sys.argv) > 2 else HERE
    people = json.loads(open(src, encoding='utf-8').read().split('=', 1)[1].rstrip().rstrip(';'))['people']
    made = {k: build(k, people, out) for k in SKINS}      # both must succeed before either file is replaced
    for k, (data, notes) in made.items(): open(os.path.join(out, k + '.pdf'), 'wb').write(data)
    print('Built navy.pdf and maroon.pdf.', '; '.join(made['navy'][1]) or 'No corrections to draw.')
