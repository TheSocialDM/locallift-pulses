#!/usr/bin/env python3
"""Rival change labels: when the head to head row is undecided ("ask" or "even"), say "Compare totals"
instead of "We still win" / "We are still ahead here". Runs on every live/<app>/v3/index.html.
Usage: python3 tools/neutral_row_labels.py 2026-12-16a"""
import sys, re, glob, pathlib
V = sys.argv[1]
R = [
 ("${c.flip?'They win now':'We still win'}", "${c.flip?'They win now':rowW(c)==='us'?'We still win':'Compare totals'}"),
 ("${c.flip?'They win this row now':'We still win'}", "${c.flip?'They win this row now':rowW(c)==='us'?'We still win':'Compare totals'}"),
 ("${c.flip?'Now lower than ours':'We are still ahead here'}", "${c.flip?'Now lower than ours':rowW(c)==='us'?'We are still ahead here':'Compare totals'}"),
 ("ra-pill ${c.flip?'':'us'}", "ra-pill ${c.flip?'':rowW(c)==='us'?'us':'ask'}"),
]
FN = "const rowW=c=>{const i=((D&&D.compete&&D.compete.items)||[]).find(x=>x.name===c.rival),r=i&&(i.vs||[]).find(v=>v[0]===c.row);return r?r[3]:'ask'};\n"
CSS = ".pill.ask{border:0;background:#f5f5f7;color:#1d1d1f;font-weight:700}.pill.ask:before{background:#8e8e93}.ra-pill.ask:before{background:#8e8e93}@media (prefers-color-scheme:dark){.pill.ask{background:#2c2c2e;color:#f5f5f7}}\n</style>"
for f in sorted(glob.glob('live/*/v3/index.html')):
    p = pathlib.Path(f); s = p.read_text()
    if 'const rowW=' not in s:
        for a, b in R:
            assert s.count(a) == 1, (f, a, s.count(a)); s = s.replace(a, b)
        a = "pill ${c.flip?'them':'us'}"; assert s.count(a) == 2, f
        s = s.replace(a, "pill ${c.flip?'them':rowW(c)==='us'?'us':'ask'}")
        a = "const chgCard=()=>"; assert s.count(a) == 1, f; s = s.replace(a, FN + a)
        i = s.rfind('</style>', 0, s.find('<script>', s.find('<body'))); assert i > 0
        s = s[:i] + CSS + s[i + 8:]
    s, n = re.subn(r"const APPV='[^']+'", f"const APPV='{V}'", s); assert n == 1, f
    p.write_text(s); (p.parent / 'version.txt').write_text(V); print('ok', f)
