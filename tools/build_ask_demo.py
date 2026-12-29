"""Demo of 'Ask Mia / Ask Ava' on the agent page: team/<key>/leasing-demo/. Built from the live leasing page.
Nothing sends: no tracking, no specials sign up, handoff shows a sample. Usage: python3 tools/build_ask_demo.py montage live/montage-r8x2 Mia Montage"""
import sys,re,pathlib
key,app,nm,prop=sys.argv[1:5]
s=pathlib.Path(f'team/{key}/leasing/index.html').read_text()
if 'name="robots"' not in s: s=s.replace('<title>','<meta name="robots" content="noindex,nofollow">\n<title>',1)
s,n=re.subn(r'<script[^>]*lltrack\.js[^>]*></script>\s*','',s);assert n==1
s,n=re.subn(r"fetch\(HOOK,\{method:'POST',mode:'no-cors',body:f\}\)","Promise.resolve()",s);assert n==1
s,n=re.subn(r"var HOOK='[^']*';","",s);assert n==1
s=s.replace('<main','<div style="background:#1d1d1f;color:#fff;text-align:center;font:600 13px/1.4 system-ui,sans-serif;padding:8px 12px">Demo page. Nothing here sends.</div>\n<main',1)
a=re.search(r'<div class="ft">.*?<br>(?:[^<·]*· )?([^<]*\d{5})',s,re.S);addr=a.group(1).strip()
face='mia-face.jpg' if nm=='Mia' else 'ava-face.jpg'
s=s.replace('</body>',f'<script src="../../../guide/ask.js?v=1" data-key="{key}" data-name="{nm}" data-property="{prop}" data-facts="../../../{app}/data.json" data-addr="{addr}" data-face="../../../guide/{face}" data-demo="1" defer></script>\n</body>',1)
assert '/api/r/' not in s and 'googletagmanager' not in s
o=pathlib.Path(f'team/{key}/leasing-demo');o.mkdir(exist_ok=True);(o/'index.html').write_text(s);print(o,addr)
