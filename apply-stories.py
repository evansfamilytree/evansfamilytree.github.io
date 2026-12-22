#!/usr/bin/env python3
"""Applies story edits that relatives sent from the website's "Edit story" button.

The button posts to the corrections Google Form with Full name = STORY EDIT and the new text in
"Anything else we should know?" (line breaks sent as the pilcrow sign).
Usage: python3 apply-stories.py responses.csv [--write]     Without --write it only lists what it would do.
Changes only "story" and "storyEdit" in people.js. stories-log.json keeps every earlier version.
Undo: python3 apply-stories.py --restore <person id> --write   (puts back the text before the latest edit)
"""
import csv, json, os, re, sys, time
from datetime import datetime
from zoneinfo import ZoneInfo
os.chdir(os.path.dirname(os.path.abspath(__file__)))
EMAIL = re.compile(r'[^\s@]+@[^\s@]+\.[A-Za-z]{2,}')
PHONE = re.compile(r'(?<!\d)(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)')
LINK = re.compile(r'https?://|www\.', re.I)
STREET = re.compile(r'\b\d{1,6}\s+(?:[NSEW]\.?\s+)?(?:[A-Z0-9][\w.]*\s+){1,3}(?:Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln|Boulevard|Blvd|Court|Ct|Circle|Way|Terrace|Place|Pl)\b\.?')
def clean(t):
    t = re.sub(r'\s*¶\s*', '\n', t.replace('\r', '')); t = re.sub(r'[^\S\n]+', ' ', t)
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(l.strip() for l in t.split('\n'))).strip()
def main(a):
    write = '--write' in a; a = [x for x in a if x != '--write']
    raw = open('people.js', encoding='utf-8').read(); T = json.loads(raw.split('=', 1)[1].rstrip().rstrip(';')); P = T['people']
    log = json.load(open('stories-log.json', encoding='utf-8')) if os.path.exists('stories-log.json') else []
    n = 0
    def put(i, text, by, at, row):
        log.append(dict(pid=i, person=P[i]['name'], before=P[i]['story'], after=text, by=by, at=at, row=row)); P[i]['story'] = text
        P[i]['storyEdit'] = dict(by=by, at=at)
    if a[0] == '--restore':
        i = int(a[1]); old = [e for e in log if e['pid'] == i and not e['row'].startswith('restore')]
        if not old: sys.exit('No earlier version for that person.')
        put(i, old[-1]['before'], '', int(time.time() * 1000), 'restore ' + old[-1]['row']); P[i].pop('storyEdit'); n = 1; print('RESTORED', P[i]['name'])
    else:
        done = {(e['row'], e['pid']) for e in log}
        for r in list(csv.reader(open(a[0], encoding='utf-8-sig', newline='')))[1:]:
            r += [''] * (9 - len(r)); ts, who, full, by, text = r[0], r[1], r[2].strip(), r[7], clean(r[8])
            if full != 'STORY EDIT': continue
            m = re.fullmatch(r'\s*(.*?)\s*\(#(\d+)\)\s*', who)
            if not m or int(m[2]) >= len(P) or P[int(m[2])]['name'] != m[1]: print('HELD', ts, repr(who), 'no matching person'); continue
            i = int(m[2])
            if (ts, i) in done: continue
            by = ' '.join(by.split())[:60]; by = '' if EMAIL.search(by) or LINK.search(by) else by
            old = P[i]['story']
            why = 'the text was empty' if not text else 'longer than 8000 characters' if len(text) > 8000 else next((w for w, x in (('email address', EMAIL), ('phone number', PHONE), ('web link', LINK), ('street address', STREET)) if any(v not in old for v in x.findall(text))), '')
            if why: print('HELD', ts, m[1], 'by', by or 'unnamed', '-', why); continue
            if text == old: continue
            try: at = int(datetime.strptime(ts, '%m/%d/%Y %H:%M:%S').replace(tzinfo=ZoneInfo('America/New_York')).timestamp() * 1000)
            except ValueError: at = int(time.time() * 1000)
            put(i, text, by, at, ts); n += 1; print('APPLIED', ts, m[1], 'by', by or 'unnamed', '\n  OLD:', old or '(none)', '\n  NEW:', text)
    if n and write:
        open('people.js', 'w', encoding='utf-8').write('window.TREE=' + json.dumps(T, separators=(',', ':'), ensure_ascii=False) + ';')
        json.dump(log, open('stories-log.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(n, 'story change(s)', 'saved' if write and n else 'found; nothing saved' if n else '')
main(sys.argv[1:])
