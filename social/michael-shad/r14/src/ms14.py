"""Michael Shad personal Facebook, Jan 10 to Jan 16 2027. Approved SocialDM editorial system (base.py). 1080x1350 at 2x.
Photos (Pexels, free license): dog.jpg 4337134, framing.jpg 4642438, keys.jpg 7641991.
Fonts are not committed: install @fontsource packages and copy latin woff2 files into fonts/."""
import sys, asyncio
from base import *

def mf(brand='sdm', dark=False):
    return foot(brand, dark, right='MICHAEL SHAD')

# Sun Jan 10, MF, pet policy specifics (dog photo top, flipped; pet tag card over the edge; Italiana + Bodoni)
tag = [('Pets per home', 'Up to 2'), ('Dogs and cats', 'Yes'), ('Weight limit', '75 lb'), ('Breed list', 'Linked'), ('Assistance animals', 'Not pets')]
T['ms-0110-pets'] = S(f"""
<div class="photo" style="left:0;right:0;top:0;height:690px;{ph('dog','50% 62%','cover')};transform:scaleX(-1)"></div>
<div class="mono eyeR" style="color:#FAFAF8;text-shadow:0 1px 10px rgba(0,0,0,.55)">Apartment communities</div>
<div style="position:absolute;left:590px;top:560px;width:420px;height:560px;background:#FFFFFF;border:3px solid #0E0E0E;border-radius:28px;transform:rotate(3deg);box-shadow:0 18px 40px rgba(14,14,14,.18)">
  <div style="position:absolute;left:50%;top:30px;width:44px;height:44px;margin-left:-22px;border-radius:50%;border:3px solid #0E0E0E;background:#FAFAF8"></div>
  <div style="position:absolute;left:36px;top:100px"><span class="ex">Example</span></div>
  <div style="position:absolute;left:36px;right:36px;top:168px">
  {''.join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:15px 0;border-bottom:1px solid #DAD6CE"><span style="font-size:24px;color:#3A3631;white-space:nowrap">{k}</span><span style="font-size:27px;font-weight:700;color:{"#D2321E" if v=="Not pets" else "#0E0E0E"}">{v}</span></div>' for k,v in tag)}
  </div>
</div>
<div class="ital" style="position:absolute;left:76px;width:500px;top:740px;font-size:84px;line-height:1.02;white-space:nowrap;color:#0E0E0E">“Pet friendly”</div>
<div class="bod it red" style="position:absolute;left:80px;width:480px;top:845px;font-size:64px;line-height:1.08">means what,<br>exactly?</div>
<div style="position:absolute;left:80px;width:480px;top:1040px;font-size:31px;line-height:1.35;color:#3A3631">Renters ask about their own pet,<br>so the policy needs the details.</div>
{mf('sdm')}
""")

# Mon Jan 11, Realtors, automated home value estimates (soft white, Big Shoulders, range bar)
T['ms-0111-value'] = S(f"""
<div class="mono red eye">For agents</div><div class="eyeR" style="top:74px"><span class="ex">Illustrative</span></div>
<div class="bsd" style="position:absolute;left:76px;right:80px;top:150px;font-size:128px;line-height:.9;font-weight:800;text-transform:uppercase;color:#0E0E0E;letter-spacing:-.01em">The estimate<br>may miss<br><span class="red">what’s inside.</span></div>
<div style="position:absolute;left:80px;right:80px;top:560px">
  <div class="mono" style="font-size:24px;color:#6B665E">Automated value range</div>
  <div style="position:relative;height:150px;margin-top:20px">
    <div style="position:absolute;left:0;right:0;top:60px;height:6px;background:#0E0E0E"></div>
    <div style="position:absolute;left:220px;width:480px;top:44px;height:38px;background:#D2321E"></div>
    <div style="position:absolute;left:216px;top:20px;width:6px;height:86px;background:#0E0E0E"></div>
    <div style="position:absolute;left:698px;top:20px;width:6px;height:86px;background:#0E0E0E"></div>
    <div class="bsd" style="position:absolute;left:150px;top:112px;font-size:44px;font-weight:500;color:#0E0E0E">$412K</div>
    <div class="bsd" style="position:absolute;left:640px;top:112px;font-size:44px;font-weight:500;color:#0E0E0E">$468K</div>
  </div>
</div>
<div class="mono red" style="position:absolute;left:80px;top:810px;font-size:26px">What it may not know</div>
<div style="position:absolute;left:80px;right:80px;top:856px">
{''.join(f'<div style="display:flex;align-items:center;gap:24px;padding:16px 0;border-bottom:1px solid #DAD6CE"><span class="bsd" style="font-size:46px;font-weight:800;color:#D2321E;width:40px">?</span><span style="font-size:36px;color:#0E0E0E">{x}</span></div>' for x in ['The kitchen redone last spring','The roof replaced in 2025','The view from the back yard'])}
</div>
{mf('ll')}
""")

# Tue Jan 12, MF, lease terms (black, Oswald, month ruler)
offered = {6: '6', 12: '12', 15: '15'}
ticks = ''.join(
    f'<div style="position:absolute;left:{i*50}px;bottom:0;width:{4 if i%3==0 else 2}px;height:{60 if i%3==0 else 30}px;background:{"#FAFAF8" if i%3==0 else "#6B665E"}"></div>'
    for i in range(0, 19))
labels = ''.join(
    f'<div style="position:absolute;left:{m*50-46}px;top:-118px;width:96px;height:80px;display:flex;align-items:center;justify-content:center;'
    f'{"background:#D2321E;color:#FAFAF8" if m in offered else "border:2px solid #FAFAF8;color:#FAFAF8"}" class="osw"><span style="font-size:46px">{m}</span></div>'
    for m in (3, 6, 9, 12, 15, 18))
T['ms-0112-terms'] = S(f"""
<div class="mono eye" style="color:#D2321E">Apartment communities</div><div class="eyeR" style="top:74px"><span class="ex">Illustrative</span></div>
<div class="osw" style="position:absolute;left:76px;right:80px;top:150px;font-size:128px;line-height:.98;color:#FAFAF8">How long<br>can I <span class="red">sign for?</span></div>
<div style="position:absolute;left:90px;width:900px;top:640px;height:60px">
  {labels}
  {ticks}
</div>
<div class="mono" style="position:absolute;left:80px;top:730px;font-size:22px;color:#CFCAC1">Lease length in months</div>
<div style="position:absolute;left:80px;top:800px;display:flex;gap:28px;align-items:center">
  <div style="width:34px;height:34px;background:#D2321E"></div><span class="mono" style="font-size:22px;color:#FAFAF8">Offered</span>
  <div style="width:34px;height:34px;border:2px solid #FAFAF8;margin-left:20px"></div><span class="mono" style="font-size:22px;color:#CFCAC1">Not offered</span>
</div>
<div style="position:absolute;left:80px;right:80px;top:930px;font-size:34px;line-height:1.35;color:#CFCAC1">Many renters search with a lease length<br>already in mind.</div>
{mf('sdm', True)}
""", bg='#0E0E0E')

# Wed Jan 13, Realtors, new construction (framing photo top with diagonal edge, Anton below)
T['ms-0113-newbuild'] = S(f"""
<div class="photo" style="left:0;right:0;top:0;height:780px;{ph('framing','30% 55%','1500px auto')};clip-path:polygon(0 0,100% 0,100% 74%,0 100%)"></div>
<div class="mono eye" style="color:#FAFAF8;text-shadow:0 1px 10px rgba(0,0,0,.5)">For agents</div>
<div class="anton" style="position:absolute;left:76px;right:80px;top:800px;font-size:118px;line-height:.98;color:#0E0E0E">New build.<br><span class="red">New questions.</span></div>
<div style="position:absolute;left:80px;right:80px;top:1060px;font-size:32px;line-height:1.35;color:#3A3631">Builder rules for buyer’s agents can vary,<br>and some buyers find out too late.</div>
{mf('ll')}
""")

# Thu Jan 14, MF, work from home renters (warm paper, red signal arcs, Fraunces questions)
qs = ['Which internet providers<br>serve the building?', 'Is there a shared workspace,<br>and when is it open?', 'Can I take a video call<br>somewhere besides home?']
T['ms-0114-workfromhome'] = S(f"""
<div class="mono red eye">Apartment communities</div><div class="eyeR" style="top:74px"><span class="ex">Examples</span></div>
<svg style="position:absolute;right:70px;top:150px" width="300" height="230" viewBox="0 0 300 230">
  <path d="M20 110 A185 185 0 0 1 280 110" fill="none" stroke="#D2321E" stroke-width="22" stroke-linecap="round"/>
  <path d="M68 158 A118 118 0 0 1 232 158" fill="none" stroke="#D2321E" stroke-width="22" stroke-linecap="round"/>
  <path d="M114 202 A52 52 0 0 1 186 202" fill="none" stroke="#D2321E" stroke-width="22" stroke-linecap="round"/>
</svg>
<div class="fra" style="position:absolute;left:76px;width:640px;top:150px;font-size:84px;line-height:1.05;font-weight:600;color:#0E0E0E;letter-spacing:-.02em">Renters who work from home <span class="it red" style="font-weight:400">ask more.</span></div>
<div style="position:absolute;left:80px;right:80px;top:560px">
{''.join(f'<div style="display:flex;gap:30px;padding:30px 0;border-top:2px solid #0E0E0E"><span class="mono red" style="font-size:26px;padding-top:10px">0{i+1}</span><span class="fra it" style="font-size:46px;line-height:1.16;color:#0E0E0E">{q}</span></div>' for i,q in enumerate(qs))}
</div>
{mf('sdm')}
""", bg='#E8E4DC')

# Fri Jan 15, Realtors, short term rental rules (soft white, arched photo right, Bodoni, who decides rows)
rows = [('City or county', 'Permits, taxes and limits'), ('HOA or condo', 'May restrict rentals'), ('Zoning', 'Varies by address')]
T['ms-0115-shortterm'] = S(f"""
<div class="mono red eye">For agents</div>
<div class="photo" style="left:600px;width:400px;top:80px;height:640px;border-radius:200px 200px 0 0;{ph('keys','52% 60%','cover')}"></div>
<div class="bod" style="position:absolute;left:76px;width:500px;top:170px;font-size:84px;line-height:1.04;color:#0E0E0E">Can I rent<br>it out<br><span class="it red">short term?</span></div>
<div style="position:absolute;left:80px;width:480px;top:580px;font-size:31px;line-height:1.35;color:#3A3631">The answer depends<br>on the address.</div>
<div class="mono" style="position:absolute;left:80px;top:790px;font-size:24px;color:#6B665E">What may apply</div>
<div style="position:absolute;left:80px;right:80px;top:836px">
{''.join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:20px 0;border-top:2px solid #0E0E0E"><span class="bod" style="font-size:44px;color:#0E0E0E">{a}</span><span class="mono red" style="font-size:22px">{b}</span></div>' for a,b in rows)}
</div>
{mf('ll')}
""")

# Sat Jan 16, MF, "select homes" (black, building elevation grid, DM Sans)
red = {(0,1),(1,4),(2,0),(2,3),(3,5),(4,2)}
outl = {(0,4),(1,1),(3,2),(4,5)}
grid = ''.join(
    f'<div style="height:84px;{"background:#D2321E" if (r,c) in red else ("border:4px solid #0E0E0E;background:#FFFFFF" if (r,c) in outl else "background:#E2DED6")}"></div>'
    for r in range(5) for c in range(6))
T['ms-0116-select'] = S(f"""
<div class="mono red eye">Apartment communities</div><div class="eyeR" style="top:74px"><span class="ex">Illustrative</span></div>
<div style="position:absolute;left:76px;right:80px;top:150px;font-size:96px;line-height:1.02;font-weight:700;color:#0E0E0E;letter-spacing:-.035em">“Select homes.”<br><span class="red">Which ones?</span></div>
<div style="position:absolute;left:80px;width:560px;top:440px;padding:28px;border:2px solid #0E0E0E;display:grid;grid-template-columns:repeat(6,1fr);gap:14px">{grid}</div>
<div style="position:absolute;left:690px;right:80px;top:470px">
  <div style="width:56px;height:56px;background:#D2321E"></div>
  <div style="font-size:30px;line-height:1.3;color:#0E0E0E;margin-top:18px">Washer and dryer<br>in the home</div>
  <div style="width:56px;height:56px;border:4px solid #0E0E0E;margin-top:56px"></div>
  <div style="font-size:30px;line-height:1.3;color:#0E0E0E;margin-top:18px">Renovated interior</div>
  <div style="width:56px;height:56px;background:#E2DED6;margin-top:56px"></div>
  <div style="font-size:30px;line-height:1.3;color:#0E0E0E;margin-top:18px">Neither</div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1000px;font-size:34px;line-height:1.35;color:#3A3631">Name the floor plans, or a renter has to call.</div>
{mf('sdm')}
""")

if __name__ == '__main__':
    asyncio.run(render(sys.argv[1:] or None))
