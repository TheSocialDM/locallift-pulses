"""Michael Shad personal Facebook, Dec 20 to 26 2026. Approved SocialDM editorial system (base.py). 1080x1350 at 2x.
Dec 21 and Dec 23 are Field Notes week 5, What is hype (approved copy).
Photos: Pexels 7054757 (paper stack), 2182981 (pitch at laptop), 2003154 (string lights)."""
import sys, asyncio
from base import *

def mf(brand='sdm', dark=False):
    return foot(brand, dark, right='MICHAEL SHAD')

# Sun Dec 20, MF, one address, three place names (warm paper, address label)
rows = [('Mailing city', 'Eastfield'), ('Jurisdiction', 'Unincorporated county'), ('What locals call it', 'The Mill District')]
T['ms-1220-place'] = S(f"""
<div class="mono red eye">Apartment communities</div>
<div class="fra" style="position:absolute;left:76px;right:80px;top:150px;font-size:92px;line-height:.98;font-weight:900;color:#0E0E0E;letter-spacing:-.02em">One address.<br><span class="it red" style="font-weight:600">Three place names.</span></div>
<div style="position:absolute;left:80px;right:80px;top:420px;background:#FAFAF8;padding:34px 40px 18px;box-shadow:0 18px 44px rgba(14,14,14,.12)">
  <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:18px;border-bottom:2px solid #0E0E0E"><span class="mono" style="font-size:22px;color:#0E0E0E">One community</span><span class="ex">Illustrative</span></div>
  {''.join(f'<div style="display:grid;grid-template-columns:330px 1fr;align-items:baseline;padding:24px 0;border-bottom:1px solid #DAD6CE"><span class="mono" style="font-size:21px;color:#6B665E">{k}</span><span class="fra" style="font-size:40px;font-weight:600;color:#0E0E0E">{v}</span></div>' for k,v in rows)}
  <div style="padding:20px 0 8px"><span class="mono" style="font-size:20px;color:#6B665E">Example names, not a real place</span></div>
</div>
<div class="fra it" style="position:absolute;left:80px;right:80px;top:1000px;font-size:42px;line-height:1.2;color:#0E0E0E;font-weight:400">Renters search by the name <span class="red">they know.</span></div>
{mf('sdm')}
""", bg='#E8E4DC')

# Mon Dec 21, Realtors, Field Notes week 5 (black, grayscale photo band, Anton)
T['ms-1221-hype'] = S(f"""
<div class="mono eye" style="color:#D2321E">For agents</div>
<div class="anton" style="position:absolute;left:78px;right:80px;top:150px;font-size:92px;line-height:.98;color:#FAFAF8">“Guaranteed”<br><span style="color:#D2321E">AI recommendations?</span></div>
<div class="photo" style="left:0;right:0;top:400px;height:470px;{ph('p7054757','40% 60%')};filter:grayscale(1) contrast(1.05)"></div>
<div class="ins it" style="position:absolute;left:80px;right:80px;top:925px;font-size:76px;line-height:1.02;color:#FAFAF8">Keep your wallet closed.</div>
<div style="position:absolute;left:80px;right:80px;top:1030px;font-size:29px;line-height:1.3;color:#CFCAC1">Nobody outside the company controls those answers.</div>
{mf('ll', True)}
""", bg='#0E0E0E')

# Tue Dec 22, Realtors, buyer agreements (charcoal, tilted document card)
fields = [('Services', 'What the agent will do'), ('Compensation', 'A clear amount or rate'), ('Negotiable?', 'Yes, not set by law')]
T['ms-1222-agreement'] = S(f"""
<div class="mono eye" style="color:#D2321E">For agents</div>
<div class="ins" style="position:absolute;left:78px;right:80px;top:150px;font-size:84px;line-height:1.02;color:#FAFAF8">Some buyers ask AI about this <span class="it" style="color:#D2321E">before they call you.</span></div>
<div style="position:absolute;left:120px;right:120px;top:450px;height:560px;background:#FAFAF8;padding:40px 44px;transform:rotate(-2deg);box-shadow:0 24px 60px rgba(0,0,0,.45)">
  <div style="display:flex;justify-content:space-between;align-items:center"><span class="mono" style="font-size:20px;color:#6B665E">Illustrative summary</span><span class="ex">Illustrative</span></div>
  <div class="ins" style="font-size:52px;color:#0E0E0E;margin-top:20px;padding-bottom:18px;border-bottom:2px solid #0E0E0E">Written buyer agreement</div>
  {''.join(f'<div style="padding:20px 0;border-bottom:1px solid #DAD6CE"><div class="mono" style="font-size:20px;color:#6B665E">{k}</div><div class="news" style="font-size:34px;color:#0E0E0E;margin-top:6px">{v}</div></div>' for k,v in fields)}
</div>
<div style="position:absolute;left:80px;right:80px;top:1060px;font-size:27px;line-height:1.32;color:#CFCAC1">Since Aug 17, 2024, many agents sign one before touring a home.</div>
{mf('ll', True)}
""", bg='#1E1D1B')

# Wed Dec 23, MF, Field Notes week 5 (soft white, tall photo column right, quote rows)
quotes = ['Guaranteed recommendations.', 'We’ll install your AI file.', 'We’ll get you on Wikipedia.']
T['ms-1223-pitches'] = S(f"""
<div class="photo" style="right:0;top:0;width:380px;height:1350px;{ph('p2182981','42% 40%')}"></div>
<div style="position:absolute;right:0;top:440px;width:270px;height:390px;backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 50px),linear-gradient(180deg,transparent 0,#000 50px,#000 330px,transparent 390px);-webkit-mask-composite:source-in;mask-composite:intersect"></div>
<div class="mono red" style="position:absolute;left:80px;top:80px;font-size:28px">Apartment marketing</div>
<div class="bod" style="position:absolute;left:78px;width:560px;top:150px;font-size:78px;line-height:1.02;color:#0E0E0E">Three AI pitches <span class="it red">worth a closer look.</span></div>
<div style="position:absolute;left:80px;width:540px;top:520px">
  {''.join(f'<div style="display:grid;grid-template-columns:70px 1fr;padding:26px 0;border-top:1px solid #DAD6CE"><span class="bod red" style="font-size:96px;line-height:.8">“</span><span class="bod it" style="font-size:44px;line-height:1.1;color:#0E0E0E">{q}</span></div>' for q in quotes)}
  <div style="border-top:1px solid #DAD6CE;padding-top:22px;font-size:26px;line-height:1.32;color:#3A3631">Ask how they’d measure the result.</div>
</div>
<div class="foot" style="left:80px;right:420px;bottom:80px"><img src="{LG}socialdm-color.png" style="height:112px;display:block"><span class="url" style="color:#0E0E0E">MICHAEL SHAD</span></div>
""")

# Thu Dec 24, MF, January renters (soft white, red header band, January calendar)
cells = ['']*5 + [str(d) for d in range(1, 32)]
cells += ['']*(42-len(cells))
def cell(c):
    if c == '15':
        return '<div style="height:68px;display:flex;align-items:center;justify-content:center"><span style="width:62px;height:62px;border:4px solid #D2321E;border-radius:50%;display:flex;align-items:center;justify-content:center" class="mono red"><b style="font-size:30px;letter-spacing:0">15</b></span></div>'
    return f'<div class="mono" style="height:68px;display:flex;align-items:center;justify-content:center;font-size:28px;letter-spacing:0;color:#FAFAF8">{c}</div>'
T['ms-1224-january'] = S(f"""
<div class="mono red eye">Apartment communities</div>
<div class="news" style="position:absolute;left:78px;right:80px;top:150px;font-size:92px;line-height:1;color:#0E0E0E;letter-spacing:-.015em">January renters<br>are <span class="it red">searching now.</span></div>
<div style="position:absolute;left:0;right:0;top:420px;bottom:0;background:#0E0E0E"></div>
<div style="position:absolute;left:80px;right:80px;top:470px">
  <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #FAFAF8;padding-bottom:12px"><span class="mono" style="font-size:24px;color:#FAFAF8">January 2027</span><span class="ex">Illustrative</span></div>
  <div style="display:grid;grid-template-columns:repeat(7,1fr);margin-top:8px">{''.join(f'<div class="mono" style="text-align:center;font-size:20px;color:#A8A39A;padding:10px 0">{d}</div>' for d in 'SMTWTFS')}{''.join(cell(c) for c in cells[:42])}</div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1040px;font-size:30px;line-height:1.3;color:#CFCAC1"><span class="news it" style="font-size:36px;color:#FAFAF8">“Available now”</span> doesn’t answer “by January 15.”</div>
{mf('sdm', True)}
""")

# Fri Dec 25, Christmas (warm black, tilted postcard photo, Italiana)
T['ms-1225-christmas'] = S(f"""
<div style="position:absolute;left:110px;top:120px;width:860px;height:640px;background:#FAFAF8;padding:24px;transform:rotate(-3deg);box-shadow:0 30px 70px rgba(0,0,0,.55)">
  <div class="photo" style="position:relative;width:100%;height:100%;{ph('p2003154','50% 50%')}"></div>
</div>
<div class="ital" style="position:absolute;left:80px;right:80px;top:850px;font-size:110px;line-height:1;color:#FAFAF8">Merry Christmas.</div>
<div style="position:absolute;left:80px;right:80px;top:990px;font-size:31px;line-height:1.35;color:#CFCAC1">This year’s lesson, from my desk: <span style="color:#FAFAF8">the businesses AI described well had written things down.</span></div>
{mf('sdm', True)}
""", bg='#141312')

# Sat Dec 26, Realtors, one name everywhere (soft white, three name versions, red bracket)
names = [('Katherine Wellbrook', 'License'), ('Kate Wellbrook', 'Website'), ('K. Wellbrook, Realty Group', 'Old portal profile')]
T['ms-1226-names'] = S(f"""
<div class="mono red eye">For agents</div>
<div class="syne" style="position:absolute;left:76px;right:80px;top:150px;font-size:100px;line-height:.98;font-weight:800;color:#0E0E0E;letter-spacing:-.02em">Which one<br>is <span class="red">you?</span></div>
<div style="position:absolute;right:80px;top:400px"><span class="ex">Example</span></div>
<div style="position:absolute;left:80px;width:760px;top:470px">
  {''.join(f'<div style="padding:26px 0;border-bottom:1px solid #DAD6CE"><div class="mono" style="font-size:21px;color:#6B665E">{w}</div><div class="news" style="font-size:54px;color:#0E0E0E;margin-top:6px">{n}</div></div>' for n,w in names)}
</div>
<div style="position:absolute;left:870px;width:40px;top:490px;height:430px;border:4px solid #D2321E;border-left:none"></div>
<div style="position:absolute;left:80px;right:80px;top:990px;font-size:32px;line-height:1.3;color:#0E0E0E">Reviews, profiles and articles may not add up <span class="news it red" style="font-size:38px">if the name keeps changing.</span></div>
{mf('ll')}
""")

if __name__ == '__main__':
    asyncio.run(render(sys.argv[1:] or None))
