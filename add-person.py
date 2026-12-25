#!/usr/bin/env python3
"""Adds a new relative to the chart: people.js, both website backgrounds and both print designs.
Usage: python3 add-person.py spec.json        Always run it in a DRAFT COPY of the site first (see the nightly job).
spec.json: {"name": "Anna Pyle", "st": "c", "cx": 844, "cy": 253, "born": "", "died": "", "bplace": "", "dplace": "",
            "lines": [[x1, y1, x2, y2], ...], "remove_lines": [[x1, y1, x2, y2], ...]}
st: c confirmed by records, p probable, a adoptive family, l living (no marker). Coordinates are chart points, 1728 x 1152,
y down; cy is the height of the connector line. Lines stop 3 pt before text and meet other lines exactly.
"""
import importlib.util, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
m = importlib.util.spec_from_file_location('b', os.path.join(H, 'print', 'build-pdfs.py')); B = importlib.util.module_from_spec(m); m.loader.exec_module(B)
S = json.load(open(sys.argv[1], encoding='utf-8')); f = os.path.join(H, 'people.js')
T = json.loads(open(f, encoding='utf-8').read().split('=', 1)[1].rstrip().rstrip(';')); P = T['people']
fix = {k: S.get(k, '') for k in ('name', 'born', 'died', 'bplace', 'dplace')}
L = B.lines_for(dict(name=S['name'], fix=fix)); hw = max(B.tw(l[0], l[2]) for l in L) / 2 + 8
cx, cy = float(S['cx']), float(S['cy']); y0, y1 = cy + L[0][1] - 11, cy + L[-1][1] + 5
p = dict(id=len(P), name=S['name'], sub=[l[0] for l in L if l[2] < 9.5], st=S['st'], x=round(cx - hw, 1), y=round(y0, 1), w=round(2 * hw, 1), h=round(y1 - y0, 1), story='', docs=[], cx=cx, cy=cy, L=L, added=True)
for o in P:
    if p['x'] < o['x'] + o['w'] and o['x'] < p['x'] + p['w'] and p['y'] < o['y'] + o['h'] and o['y'] < p['y'] + p['h']: print('WARNING overlaps', o['name'])
gone = [tuple(l) for l in S.get('remove_lines', [])]
for m in re.finditer(r'<path fill="none"[^>]*d="M ([\d.]+) ([\d.]+) L ([\d.]+) ([\d.]+) "', open(os.path.join(H, 'print', 'navy.svg'), encoding='utf-8').read()):
    a, b, c, d = float(m[1]), 1152 - float(m[2]), float(m[3]), 1152 - float(m[4])
    if any(abs(a-g[0]) + abs(b-g[1]) + abs(c-g[2]) + abs(d-g[3]) < .01 for g in gone): continue
    if min(a, c) < cx + hw - 5 and max(a, c) > cx - hw + 5 and min(b, d) < y1 - 2 and max(b, d) > y0 + 2: print('WARNING text touches the line', [a, b, c, d])
P.append(p)
for g in ('bg-navy.svg', 'bg-maroon.svg', 'print/navy.svg', 'print/maroon.svg'):
    g = os.path.join(H, g); s = open(g, encoding='utf-8').read()
    tpl = re.search(r'<path fill="none" stroke-width="0\.6"[^>]*d="[^"]*"[^>]*/>', s)[0]
    n = lambda v: f'{v:.6f}'.rstrip('0').rstrip('.')
    d = lambda l: f'M {n(l[0])} {n(1152 - l[1])} L {n(l[2])} {n(1152 - l[3])} '
    for l in S.get('remove_lines', []):
        hit = [e for e in re.findall(r'<path fill="none"[^>]*/>\n?', s) if f'd="{d(l)}"' in e]
        if len(hit) != 1: sys.exit(f'STOP: {g}: line {l} found {len(hit)} times')
        s = s.replace(hit[0], '')
    i = s.rindex('</svg>'); s = s[:i] + ''.join(re.sub(r' d="[^"]*"', f' d="{d(l)}"', tpl) + '\n' for l in S['lines']) + s[i:]
    open(g, 'w', encoding='utf-8').write(s)
open(f, 'w', encoding='utf-8').write('window.TREE=' + json.dumps(T, separators=(',', ':'), ensure_ascii=False) + ';')
print('Added', p['id'], p['name'], L)
