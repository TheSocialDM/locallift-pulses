"""Michael Shad personal Facebook, Dec 27 2026 to Jan 2 2027. Approved SocialDM editorial system (base.py). 1080x1350 at 2x.
Photos: Pexels 25913168 (hand mirror), 4062193 (phone and house, grayscale, brand name retouched), 30538464 (toast), 34873755 (aerial).
Fonts are not committed: install @fontsource packages and copy latin woff2 files into fonts/."""
import sys, asyncio
from base import *

def mf(brand='sdm', dark=False):
    return foot(brand, dark, right='MICHAEL SHAD')
sup = lambda n: f'<sup style="font-family:Mono;font-weight:500;font-size:30px;color:#D2321E;vertical-align:super;line-height:0;margin-left:4px">{n}</sup>'

# Sun Dec 27, MF, the links around an AI answer (soft white, book page with footnotes)
notes = [('1', 'Resident review', 'Posted last month'), ('2', 'Listing site', 'Last updated 2022'), ('?', 'Your own website', 'Not linked')]
T['ms-1227-footnotes'] = S(f"""
<div class="mono red eye">Apartment communities</div><div class="eyeR" style="top:74px"><span class="ex">Illustrative</span></div>
<div class="bod" style="position:absolute;left:76px;right:60px;top:146px;font-size:108px;line-height:1;white-space:nowrap;color:#0E0E0E">Read the <span class="it red">footnotes.</span></div>
<div class="mono" style="position:absolute;left:80px;top:330px;font-size:22px;color:#6B665E">An AI answer</div>
<div class="news" style="position:absolute;left:80px;right:90px;top:376px;font-size:56px;line-height:1.28;color:#0E0E0E">“The community allows two pets{sup(1)} and has no covered parking.{sup(2)}”</div>
<div style="position:absolute;left:80px;width:240px;top:668px;border-top:4px solid #0E0E0E"></div>
<div style="position:absolute;left:80px;right:80px;top:700px">
  {''.join(f'<div style="display:grid;grid-template-columns:60px 1fr auto;align-items:baseline;padding:20px 0;border-bottom:1px solid #DAD6CE"><span class="mono red" style="font-size:28px">{n}</span><span class="news it" style="font-size:42px;color:#0E0E0E">{a}</span><span class="mono" style="font-size:22px;color:{"#D2321E" if n=="?" else "#6B665E"}">{b}</span></div>' for n,a,b in notes)}
</div>
<div style="position:absolute;left:80px;right:80px;top:1010px;font-size:32px;line-height:1.35;color:#3A3631">The links around an answer can show who is<br>speaking for your community.</div>
{mf('sdm')}
""")

# Mon Dec 28, Realtors, personalized answers (full bleed dark photo, hand mirror)
T['ms-1228-mirror'] = S(f"""
<div class="photo" style="inset:0;{ph('p25913168','12% 92%','1300px auto')}"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,14,14,.82) 0,rgba(14,14,14,.6) 30%,rgba(14,14,14,0) 55%),linear-gradient(180deg,rgba(14,14,14,0) 62%,#0E0E0E 84%)"></div>
<div class="mono eye" style="color:#FAFAF8">For agents</div>
<div class="ins" style="position:absolute;left:78px;width:460px;top:170px;font-size:112px;line-height:.98;color:#FAFAF8">AI named<br>you. <span class="it">Did<br>it know<br><span style="margin-left:10px">you</span> were<br>asking?</span></div>
<div style="position:absolute;left:80px;right:80px;top:1072px;font-size:32px;line-height:1.35;color:#E8E4DC">Your chat history may shape the answer you see.</div>
{mf('ll', True)}
""", bg='#0E0E0E')

# Tue Dec 29, MF, screening criteria (soft white, giant Big Shoulders question, form rows)
ask = ['How is income counted?', 'Are guarantors accepted?', 'Which documents are needed?', 'What does the application fee cover?']
box = '<span style="width:40px;height:40px;border:4px solid #0E0E0E;display:block"></span>'
T['ms-1229-qualify'] = S(f"""
<div class="mono eye red">Apartment renters</div>
<div class="bsd" style="position:absolute;left:72px;top:140px;font-size:274px;line-height:.87;font-weight:900;color:#0E0E0E;text-transform:uppercase;letter-spacing:-.015em">Do I<br><span class="red">qualify?</span></div>
<div style="position:absolute;left:80px;right:80px;top:650px;border-top:4px solid #0E0E0E">
  {''.join(f'<div style="display:grid;grid-template-columns:72px 1fr;align-items:center;height:84px;border-bottom:1px solid #DAD6CE;font-size:38px;font-weight:500;color:#0E0E0E">{box}<span>{a}</span></div>' for a in ask)}
</div>
<div class="news it" style="position:absolute;left:80px;right:80px;top:1040px;font-size:46px;line-height:1.2;color:#0E0E0E">If it isn’t published, AI may guess.</div>
{mf('sdm')}
""")

# Wed Dec 30, Realtors, camera search (grayscale photo with red viewfinder, soft white base)
br = lambda s: f'<div style="position:absolute;width:74px;height:74px;{s}"></div>'
R='8px solid #D2321E'
T['ms-1230-camera'] = S(f"""
<div class="photo" style="left:0;right:0;top:0;height:800px;{ph('p4062193','50% 50%')};filter:grayscale(1) contrast(1.08)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:200px;background:linear-gradient(180deg,rgba(14,14,14,.7),transparent)"></div>
<div class="mono eye" style="color:#FAFAF8">For agents</div>
<div style="position:absolute;left:250px;top:170px;width:580px;height:560px">{br(f'left:0;top:0;border-left:{R};border-top:{R}')}{br(f'right:0;top:0;border-right:{R};border-top:{R}')}{br(f'left:0;bottom:0;border-left:{R};border-bottom:{R}')}{br(f'right:0;bottom:0;border-right:{R};border-bottom:{R}')}</div>
<div class="osw" style="position:absolute;left:78px;right:80px;top:850px;font-size:96px;line-height:1.04;color:#0E0E0E">Buyers can search<br><span class="red">with a camera.</span></div>
<div style="position:absolute;left:80px;right:80px;top:1080px;font-size:32px;line-height:1.35;color:#3A3631">Your yard sign is text a phone may be able to read.</div>
{mf('ll')}
""")

# Thu Dec 31, New Year's Eve (black and white toast, 2026 in Italiana, three columns)
col = [('March', 'Google’s AI Mode<br>can connect to<br>Gmail and Photos,<br>if you opt in.'), ('August', 'Apartments.com<br>joins Zillow<br>inside ChatGPT.'), ('August', 'Google shows site<br>owners how often<br>they appear<br>in AI answers.')]
T['ms-1231-nye'] = S(f"""
<div class="photo" style="right:0;top:0;width:500px;height:760px;{ph('p30538464','42% 74%','620px auto')}"></div>
<div class="mono eye" style="color:#D2321E">New Year’s Eve</div>
<div class="fra" style="position:absolute;left:76px;width:470px;top:170px;font-size:104px;line-height:1;font-weight:300;color:#FAFAF8;letter-spacing:-.025em">What<br>changed<br>in AI<br>search<br><span class="it" style="font-weight:400">in 2026.</span></div>
<div style="position:absolute;left:80px;right:80px;top:830px;display:grid;grid-template-columns:repeat(3,1fr);column-gap:34px">
  {''.join(f'<div style="border-top:4px solid #D2321E;padding-top:20px"><div class="mono" style="font-size:26px;color:#FAFAF8">{m}</div><div style="font-size:30px;line-height:1.32;color:#E8E4DC;margin-top:14px">{t}</div></div>' for m,t in col)}
</div>
{mf('sdm', True)}
""", bg='#0E0E0E')

# Fri Jan 1, MF, one question to own (soft white, question column, one circled)
qs = ['Best apartments in town?', 'Cheapest one bedroom?', 'Attached garage near the airport?', 'Apartments with a gym?', 'Any move in specials?']
def q(t):
    if 'Attached' in t:
        return (f'<div style="position:relative;padding:60px 0 52px 64px;font-size:51px;color:#0E0E0E;font-weight:600" class="news">{t}'
          '<svg style="position:absolute;left:0;top:6px;overflow:visible" width="915" height="166" preserveAspectRatio="none" viewBox="0 0 900 122"><path d="M120 22 C330 -8 720 -6 850 34 C930 66 800 112 470 116 C170 120 -10 96 10 58 C28 22 260 6 520 8" fill="none" stroke="#D2321E" stroke-width="7" stroke-linecap="round"/></svg></div>')
    return f'<div class="news" style="font-size:46px;color:#77726A;padding:16px 0">{t}</div>'
T['ms-0101-one'] = S(f"""
<div class="mono red eye">Apartment communities</div><div class="eyeR" style="top:74px"><span class="ex">Examples</span></div>
<div class="arch" style="position:absolute;left:76px;right:80px;top:146px;font-size:128px;line-height:.95;font-weight:700;color:#0E0E0E;letter-spacing:-.03em">Own one question<br><span class="red">in 2027.</span></div>
<div style="position:absolute;left:80px;right:80px;top:470px">{''.join(q(t) for t in qs)}</div>
<div style="position:absolute;left:80px;right:80px;top:1020px;font-size:32px;line-height:1.35;color:#3A3631">A narrow question can be easier to answer well.</div>
{mf('sdm')}
""")

# Sat Jan 2, Realtors, national answer, local question (nested frames, aerial photo at the center)
T['ms-0102-local'] = S(f"""
<div class="mono red eye">For agents</div>
<div class="news" style="position:absolute;left:77px;right:80px;top:148px;font-size:100px;line-height:1;white-space:nowrap;font-weight:500;color:#0E0E0E;letter-spacing:-.025em">National answer.<br><span class="it red">Local question.</span></div>
<div style="position:absolute;left:80px;right:80px;top:380px;height:640px;background:#0E0E0E">
  <div class="mono" style="position:absolute;left:30px;top:26px;font-size:24px;color:#FAFAF8">The whole country</div>
  <div style="position:absolute;left:150px;right:0;top:90px;bottom:0;background:#D2321E"><div class="mono" style="position:absolute;left:30px;top:26px;font-size:24px;color:#FAFAF8">Your metro area</div>
    <div class="photo" style="left:150px;right:0;top:90px;bottom:0;{ph('p34873755','100% 88%','1300px auto')}"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,14,.78),rgba(14,14,14,0) 34%)"></div><div class="mono" style="position:absolute;left:30px;top:26px;font-size:24px;color:#FAFAF8">Your client’s street</div></div>
  </div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1060px;font-size:32px;line-height:1.35;color:#3A3631">Ask what area, home type and dates a number covers.</div>
{mf('ll')}
""")

if __name__ == '__main__':
    asyncio.run(render(sys.argv[1:] or None))
