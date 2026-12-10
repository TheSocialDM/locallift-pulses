#!/usr/bin/env python3
"""Rewrite the "Homes available now" block on every leasing page from live/leasing-homes.json.

Daily 5:41 LocalLift Live refresh: read each property's floorplans page in a real browser,
update live/leasing-homes.json (plans + checked date), then run:
    python3 tools/refresh_leasing_homes.py
Only plans the site lists as available today. Never stamp a date the site was not read on.
"""
import json, re, sys, html
ROOT = __file__.rsplit('/tools/', 1)[0]
cfg = json.load(open(f'{ROOT}/live/leasing-homes.json'))
bad = 0
for key, p in cfg['pages'].items():
    f = f'{ROOT}/team/{key}/leasing/index.html'
    s = open(f).read()
    import datetime
    dt = datetime.date.fromisoformat(p['checked'])
    want = dt.strftime('%b ') + str(dt.day) + dt.strftime(', %Y')
    if want not in p['asof']:
        print('ASOF DATE DOES NOT MATCH checked', key, want); bad += 1; continue
    cls = 'left' if p.get('style') == 'left' else ''
    span = f'<span class="{cls}">' if cls else '<span>'
    plans = ''.join(
        f'<div class="plan"><b>{html.escape(a)}</b><div class="pr">{b}<i>starting at</i></div>{span}{html.escape(c)}</span></div>'
        for a, b, c in p['plans'])
    m = re.search(r'(<div class="plans"[^>]*>)(.*?)(</div>\s*<p class="asof")', s, re.S)
    if not m:
        print('NO PLANS BLOCK', key); bad += 1; continue
    s = s[:m.start(2)] + plans + s[m.end(2):]
    if p.get('sub'):
        s = re.sub(r'(<h2>Homes available now</h2>\s*<p class="sub">)(.*?)(</p>)', lambda m: m.group(1) + html.escape(p['sub'], quote=False) + m.group(3), s, count=1, flags=re.S)
    m2 = re.search(r'(<p class="asof"[^>]*>)(.*?)( <a href)', s, re.S)
    if not m2:
        print('NO ASOF', key); bad += 1; continue
    s = s[:m2.start(2)] + html.escape(p['asof'], quote=False) + s[m2.end(2):]
    open(f, 'w').write(s)
    print('ok', key, p['checked'])
sys.exit(1 if bad else 0)
