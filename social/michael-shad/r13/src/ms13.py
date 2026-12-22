"""Michael Shad personal Facebook, Jan 3 to Jan 9 2027. Approved SocialDM editorial system (base.py). 1080x1350 at 2x.
Photos (reused, last used over 6 weeks ago): couple.jpg (from r6, Nov 17 2026), notebook.jpg (from r5, Oct 2026).
Fonts are not committed: install @fontsource packages and copy latin woff2 files into fonts/."""
import sys, asyncio
from base import *

def mf(brand='sdm', dark=False):
    return foot(brand, dark, right='MICHAEL SHAD')

# Sun Jan 3, MF, residents search too (soft white, felt letter board of resident questions)
board = ['GUEST PARKING OVERNIGHT?', 'PACKAGE ROOM HOURS?', 'AFTER HOURS REPAIR?', 'POOL OPEN IN JANUARY?', 'HOW DO I PAY RENT?']
T['ms-0103-residents'] = S(f"""
<div class="mono red eye">Apartment communities</div><div class="eyeR" style="top:74px"><span class="ex">Illustrative</span></div>
<div class="ins" style="position:absolute;left:78px;right:80px;top:150px;font-size:122px;line-height:.98;color:#0E0E0E">Your residents<br>search <span class="it red">too.</span></div>
<div style="position:absolute;left:80px;right:80px;top:440px;height:540px;background:#1E1D1B;border:14px solid #111111;box-shadow:inset 0 0 0 1px #6B665E,0 18px 40px rgba(14,14,14,.18);
 background-image:repeating-linear-gradient(180deg,rgba(255,255,255,.06) 0 3px,transparent 3px 22px)">
  <div style="position:absolute;left:44px;right:40px;top:40px">
  {''.join(f'<div class="mono" style="font-size:38px;letter-spacing:.12em;color:#F2EFE8;line-height:1;padding:22px 0">{q}</div>' for q in board)}
  </div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1020px;font-size:32px;line-height:1.35;color:#3A3631">If the answers live behind a login,<br>a tool may find an older one.</div>
{mf('sdm')}
""")

# Mon Jan 4, Realtors, down payment help changes (photo right half, index cards left)
cards = [('2025', 'Program rules', '#E8E4DC', '#6B665E', -6), ('2026', 'Program rules', '#F1EEE8', '#6B665E', -2), ('2027', 'Check current terms', '#FFFFFF', '#D2321E', 2)]
def card(i, y, label, bg, col, rot):
    return (f'<div style="position:absolute;left:{96+i*24}px;top:{776+i*80}px;width:380px;height:190px;background:{bg};border:2px solid #0E0E0E;transform:rotate({rot}deg);box-shadow:0 10px 24px rgba(14,14,14,.12)">'
            f'<div style="height:12px;background:{"#D2321E" if i==2 else "#0E0E0E"}"></div>'
            f'<div class="mono" style="position:absolute;left:26px;top:36px;font-size:26px;color:#0E0E0E">{y}</div>'
            f'<div style="position:absolute;left:26px;top:84px;font-size:32px;font-weight:700;color:{col}">{label}</div></div>')
T['ms-0104-assistance'] = S(f"""
<div class="photo" style="left:560px;right:0;top:0;bottom:0;{ph('couple','56% 40%','auto 1350px')}"></div>
<div style="position:absolute;left:560px;right:0;bottom:0;height:300px;background:linear-gradient(180deg,rgba(14,14,14,0),rgba(14,14,14,.7))"></div>
<div class="mono red eye">For agents</div>
<div class="fra" style="position:absolute;left:76px;width:460px;top:150px;font-size:92px;line-height:1.1;font-weight:600;color:#0E0E0E;letter-spacing:-.025em">Down payment help <span class="it red" style="font-weight:400">changes.</span></div>
<div style="position:absolute;left:80px;width:430px;top:592px;font-size:32px;line-height:1.35;color:#3A3631">AI answers may not<br>keep up.</div>
<div class="eyeR" style="position:absolute;left:80px;top:708px"><span class="ex">Illustrative</span></div>
{''.join(card(i,*c) for i,c in enumerate(cards))}
<div class="foot"><img src="{LG}locallift-dark.png" style="height:60px;display:block"><span class="url" style="color:#FAFAF8">MICHAEL SHAD</span></div>
""")

# Tue Jan 5, MF, primary category (soft white, Archivo headline, dropdown mock)
opts = [('Apartment complex', True), ('Apartment building', False), ('Apartment rental agency', False), ('Condominium complex', False)]
T['ms-0105-category'] = S(f"""
<div class="mono red eye">Apartment communities</div><div class="eyeR" style="top:74px"><span class="ex">Illustrative</span></div>
<div class="arch" style="position:absolute;left:76px;right:80px;top:146px;font-size:118px;line-height:.96;font-weight:700;color:#0E0E0E;letter-spacing:-.02em">The label you<br>picked once<br><span class="red">and forgot.</span></div>
<div style="position:absolute;left:80px;width:760px;top:560px">
  <div class="mono" style="font-size:24px;color:#6B665E;margin-bottom:16px">Primary category</div>
  <div style="height:104px;border:4px solid #0E0E0E;background:#FFFFFF;display:flex;align-items:center;justify-content:space-between;padding:0 32px;font-size:42px;font-weight:700;color:#0E0E0E">Apartment complex
    <svg width="34" height="22" viewBox="0 0 34 22"><path d="M3 3 L17 18 L31 3" fill="none" stroke="#0E0E0E" stroke-width="5"/></svg></div>
  <div style="border:4px solid #0E0E0E;border-top:0;background:#FFFFFF">
  {''.join(f'<div style="height:78px;display:flex;align-items:center;padding:0 32px;font-size:36px;{"background:#D2321E;color:#FAFAF8;font-weight:700" if s else "color:#3A3631"}">{o}</div>' for o,s in opts)}
  </div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1080px;font-size:32px;line-height:1.35;color:#3A3631">Google says categories affect local ranking.</div>
{mf('sdm')}
""")

# Wed Jan 6, Realtors, compare two agents (headline on soft white, two panels below)
a = ['12 years in the area', 'Condos and townhomes', 'Mostly downtown', 'Buyers and sellers', 'English and Spanish']
b = ['Dedicated', 'Passionate', 'Committed', 'Client focused', 'Exceeds expectations']
T['ms-0106-compare'] = S(f"""
<div class="mono red eye">For agents</div><div class="eyeR" style="top:74px"><span class="ex">Examples</span></div>
<div class="bod" style="position:absolute;left:76px;right:60px;top:150px;font-size:104px;line-height:1;color:#0E0E0E">Put the bios<br><span class="it red">side by side.</span></div>
<div style="position:absolute;left:0;width:540px;top:420px;height:660px;background:#0E0E0E">
  <div class="mono" style="position:absolute;left:80px;top:50px;font-size:26px;color:#D2321E">Agent A</div>
  <div style="position:absolute;left:80px;right:40px;top:120px">{''.join(f'<div style="font-size:36px;font-weight:500;line-height:1.2;color:#FAFAF8;padding:18px 0;border-bottom:1px solid rgba(255,255,255,.22)">{x}</div>' for x in a)}</div>
</div>
<div style="position:absolute;left:540px;right:0;top:420px;height:660px;background:#E8E4DC">
  <div class="mono" style="position:absolute;left:60px;top:50px;font-size:26px;color:#6B665E">Agent B</div>
  <div style="position:absolute;left:60px;right:80px;top:120px">{''.join(f'<div class="bod it" style="font-size:40px;line-height:1.2;color:#6B665E;padding:16px 0;border-bottom:1px solid #CFCAC1">{x}</div>' for x in b)}</div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1110px;font-size:32px;line-height:1.35;color:#3A3631">Only one of these gives a comparison something to hold.</div>
{mf('ll')}
""")

# Thu Jan 7, MF, phone numbers (black, sans headline, mono number rows)
rows = [('555.010.0142', 'Website', 'Answers', '#FAFAF8'), ('555.010.0187', 'Listing site', 'Forwards', '#CFCAC1'), ('555.010.0113', 'Old ad campaign', 'Disconnected', '#D2321E'), ('555.010.0165', 'Map listing', 'Unknown', '#CFCAC1')]
def tile(n,w,st,c):
    strike = 'text-decoration:line-through;text-decoration-thickness:4px;' if st=='Disconnected' else ''
    return (f'<div style="position:relative;height:300px;border:1px solid rgba(255,255,255,.22);background:#171717">'
            f'<div class="mono" style="position:absolute;left:28px;top:26px;font-size:22px;color:#CFCAC1">{w}</div>'
            f'<div class="mono" style="position:absolute;left:28px;top:118px;font-size:40px;letter-spacing:.04em;color:{c};{strike}">{n}</div>'
            f'<div class="mono" style="position:absolute;left:28px;bottom:26px;font-size:22px;color:{c};border:2px solid {c};padding:6px 12px">{st}</div></div>')
T['ms-0107-numbers'] = S(f"""
<div class="mono eye" style="color:#D2321E">Apartment communities</div><div class="eyeR" style="top:74px"><span class="ex">Illustrative</span></div>
<div style="position:absolute;left:76px;right:80px;top:150px;font-size:78px;line-height:1.04;white-space:nowrap;font-weight:700;color:#FAFAF8;letter-spacing:-.035em">Four numbers.<br><span class="red">One leasing office.</span></div>
<div style="position:absolute;left:80px;right:80px;top:410px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
  {''.join(tile(*r) for r in rows)}
</div>
{mf('sdm', True)}
""", bg='#0E0E0E')

# Fri Jan 8, Realtors, buyer vocabulary (dictionary entry, notebook photo band at the bottom)
T['ms-0108-words'] = S(f"""
<div class="photo" style="left:0;right:0;top:930px;bottom:0;{ph('notebook','50% 30%','1180px auto')};filter:grayscale(.35)"></div>
<div style="position:absolute;left:0;right:0;top:930px;bottom:0;background:linear-gradient(180deg,rgba(14,14,14,.15),rgba(14,14,14,.78))"></div>
<div class="mono red eye">For agents</div><div class="eyeR" style="top:74px"><span class="ex">Example</span></div>
<div class="news" style="position:absolute;left:78px;right:80px;top:160px;font-size:88px;line-height:1;font-weight:600;color:#0E0E0E;letter-spacing:-.02em">in·spec·tion<br>con·tin·gen·cy</div>
<div class="news it" style="position:absolute;left:80px;top:360px;font-size:36px;color:#6B665E">noun, as agents say it</div>
<div style="position:absolute;left:80px;width:240px;top:440px;border-top:4px solid #0E0E0E"></div>
<div class="mono red" style="position:absolute;left:80px;top:480px;font-size:26px">How a buyer types it</div>
<div class="news it" style="position:absolute;left:94px;right:80px;top:540px;font-size:66px;line-height:1.14;color:#0E0E0E">“What happens if the inspection finds something wrong?”</div>
<div style="position:absolute;left:80px;right:80px;top:800px;font-size:32px;line-height:1.35;color:#3A3631">Buyers search in their own words.</div>
{mf('ll', True)}
""")

# Sat Jan 9, Realtors, school boundaries move (drawn street map top, Syne headline below)
streets = ''.join(f'<div style="position:absolute;left:0;right:0;top:{y}px;height:{h}px;background:#E2DED6"></div>' for y,h in [(90,10),(250,18),(410,10),(560,10)]) + \
          ''.join(f'<div style="position:absolute;top:0;bottom:0;left:{x}px;width:{w}px;background:#E2DED6"></div>' for x,w in [(130,10),(330,18),(560,10),(760,10),(940,18)])
T['ms-0109-boundaries'] = S(f"""
<div class="mono red eye" style="top:80px">For agents</div><div class="eyeR" style="top:74px"><span class="ex">Illustrative</span></div>
<div style="position:absolute;left:0;right:0;top:190px;height:620px;background:#F1EEE8;overflow:hidden">
  {streets}
  <svg style="position:absolute;left:0;top:-90px" width="1080" height="720" viewBox="0 0 1080 720">
    <path d="M150 140 L620 120 L700 330 L560 600 L190 560 Z" fill="rgba(14,14,14,.05)" stroke="#0E0E0E" stroke-width="6"/>
    <path d="M300 190 L840 170 L900 420 L760 640 L330 610 Z" fill="none" stroke="#D2321E" stroke-width="7" stroke-dasharray="26 16"/>
  </svg>
  <div class="mono" style="position:absolute;left:150px;top:568px;font-size:24px;color:#0E0E0E;background:#F1EEE8;padding:4px 8px">Last year’s line</div>
  <div class="mono red" style="position:absolute;left:600px;top:568px;white-space:nowrap;font-size:24px;background:#F1EEE8;padding:4px 8px">This year’s line</div>
</div>
<div class="syne" style="position:absolute;left:76px;right:80px;top:856px;font-size:96px;line-height:1.02;white-space:nowrap;font-weight:800;color:#0E0E0E;letter-spacing:-.03em">School lines<br><span class="red">can move.</span></div>
<div style="position:absolute;left:80px;right:80px;top:1082px;font-size:32px;line-height:1.35;color:#3A3631">Point buyers to the district’s own lookup.</div>
{mf('ll')}
""")

if __name__ == '__main__':
    asyncio.run(render(sys.argv[1:] or None))
