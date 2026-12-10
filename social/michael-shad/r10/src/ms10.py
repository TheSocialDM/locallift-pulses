"""Michael Shad personal Facebook, Dec 13 to 19 2026. Approved SocialDM editorial system (base.py). 1080x1350 at 2x.
Dec 14 and Dec 16 are Field Notes week 4 (approved copy)."""
import sys, asyncio
from base import *

def mf(brand='sdm', dark=False):
    return foot(brand, dark, right='MICHAEL SHAD')
def tag(t='Example', top=72):
    return f'<div style="position:absolute;right:80px;top:{top}px"><span class="ex">{t}</span></div>'

# Sun Dec 13, MF, scripts and crawlers (soft white, two overlapping page sheets)
full = [('Pet policy', 'Two pets per home'), ('Floor plans', '1 bed, 1 bath, 712 sq ft'), ('Pricing', 'From $1,540'), ('Availability', '3 homes, January')]
def sheet(rows, blank):
    out = ''
    for i, (k, v) in enumerate(rows):
        empty = blank and i > 0
        val = ('<div style="height:44px;border:3px dashed #D2321E;margin-top:8px"></div>' if empty
               else f'<div class="news" style="font-size:32px;color:#0E0E0E;margin-top:6px">{v}</div>')
        out += f'<div style="padding:12px 0 14px;border-bottom:1px solid #DAD6CE"><div class="mono" style="font-size:23px;color:#6B665E">{k}</div>{val}</div>'
    return out
T['ms-1213-scripts'] = S(f"""
<div class="mono red eye">Apartment websites</div>{tag('Illustrative')}
<div class="bsd" style="position:absolute;left:76px;right:80px;top:150px;font-size:126px;line-height:.9;font-weight:800;color:#0E0E0E;text-transform:uppercase">What a crawler<br><span style="color:#D2321E">may miss.</span></div>
<div style="position:absolute;left:80px;width:520px;top:410px;height:540px;background:#F1EFEA;padding:26px 30px">
  <div class="mono" style="font-size:23px;color:#0E0E0E;border-bottom:2px solid #0E0E0E;padding-bottom:10px">On a renter’s phone</div>{sheet(full, False)}
</div>
<div style="position:absolute;left:480px;width:520px;top:470px;height:540px;background:#FFFFFF;padding:26px 30px;box-shadow:0 20px 50px rgba(14,14,14,.16)">
  <div class="mono red" style="font-size:23px;border-bottom:2px solid #D2321E;padding-bottom:10px">Without running scripts</div>{sheet(full, True)}
</div>
<div style="position:absolute;left:80px;width:360px;top:975px;font-size:26px;line-height:1.3;color:#3A3631">Some AI crawlers read a page’s original code and skip what scripts add later.</div>
{mf('sdm')}
""")

# Mon Dec 14, Realtors, Field Notes week 4 (photo top, black type block)
T['ms-1214-vouch'] = S(f"""
<div class="mono red eye">For agents</div>
<div class="ins" style="position:absolute;left:78px;right:80px;top:150px;font-size:80px;line-height:1.04;color:#0E0E0E">You can call yourself the neighborhood expert. <span class="it red">It means more coming from someone else.</span></div>
<div class="photo" style="left:80px;top:550px;width:440px;height:560px;background-image:url('{PH}mic.jpg');background-size:960px 640px;background-position:-150px 0"></div>
<div style="position:absolute;left:580px;right:80px;top:550px">
  <div class="mono" style="font-size:22px;color:#0E0E0E;border-bottom:2px solid #0E0E0E;padding-bottom:12px">Who might vouch</div>
  {''.join(f'<div class="news it" style="font-size:36px;line-height:1.15;color:#0E0E0E;padding:16px 0;border-bottom:1px solid #DAD6CE">{x}</div>' for x in ['A local reporter','A chamber page','A neighborhood newsletter','A local podcast'])}
</div>
{mf('ll')}
""")

# Tue Dec 15, Realtors, condo buildings (arched photo, building fact sheet)
facts = [('Year built', '2008'), ('Homes in the building', '96'), ('Parking', '1 assigned space'), ('Rental rules', 'See HOA documents'), ('Pet rules', 'See HOA documents')]
T['ms-1215-building'] = S(f"""
<div class="photo" style="right:80px;top:80px;width:380px;height:640px;border-radius:190px 190px 0 0;{ph('condo','40% 30%')}"></div>
<div class="mono red" style="position:absolute;left:80px;top:80px;font-size:28px">For agents</div>
<div class="bod" style="position:absolute;left:78px;width:500px;top:160px;font-size:98px;line-height:1;color:#0E0E0E">Buyers shop <span class="it red">the building.</span></div>
<div style="position:absolute;left:80px;right:80px;top:780px">
  <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0E0E0E;padding-bottom:12px"><span class="mono" style="font-size:22px">Building notes</span><span class="ex">Example</span></div>
  {''.join(f'<div style="display:flex;align-items:baseline;padding:14px 0;border-bottom:1px solid #DAD6CE"><span class="news" style="font-size:33px;color:#0E0E0E">{k}</span><span style="flex:1;border-bottom:2px dotted #B5B0A6;margin:0 16px"></span><span class="mono" style="font-size:24px;color:{"#D2321E" if "HOA" in v else "#0E0E0E"}">{v}</span></div>' for k,v in facts)}
</div>
{mf('ll')}
""")

# Wed Dec 16, MF, Field Notes week 4 (full bleed platform photo, type at the bottom)
T['ms-1216-neighbor'] = S(f"""
<div class="photo" style="left:0;top:0;width:1080px;height:1350px;{ph('palms','48% 50%')}"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(180deg,rgba(14,14,14,0) 0%,rgba(14,14,14,.85) 35%,#0E0E0E 52%)"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:28px;color:#FAFAF8;text-shadow:0 1px 12px rgba(0,0,0,.5)">Renters and reviews</div>
<div class="fra" style="position:absolute;left:78px;right:80px;top:770px;font-size:78px;line-height:1.02;color:#FAFAF8;font-weight:400">A renter believes a neighbor over a brochure. <span class="it red" style="font-weight:600">AI tools may lean the same way.</span></div>
{mf('sdm', True)}
""", bg='#0E0E0E')

# Thu Dec 17, Realtors, three kinds of AI search (red top, black dated rows)
rows3 = [('May 2024', 'AI Overviews', 'Summaries above some Google results'), ('Oct 2024', 'ChatGPT search', 'Web answers in ChatGPT, with sources'), ('May 2025', 'AI Mode', 'A conversation mode inside Google')]
T['ms-1217-three'] = S(f"""
<div style="position:absolute;left:0;right:0;top:0;height:640px;background:#D2321E"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:28px;color:#FAFAF8">For agents</div>
<div class="syne" style="position:absolute;left:76px;right:80px;top:170px;font-size:96px;line-height:.98;font-weight:800;color:#FAFAF8;letter-spacing:-.02em">“AI search” is at least <span style="color:#0E0E0E">three places.</span></div>
<div style="position:absolute;left:80px;right:80px;top:680px">
  <div class="mono" style="font-size:24px;color:#B5B0A6;padding-bottom:10px;border-bottom:1px solid rgba(250,250,248,.3)">Launched</div>
  {''.join(f'<div style="display:grid;grid-template-columns:200px 1fr;gap:20px;padding:22px 0;border-bottom:1px solid rgba(250,250,248,.25)"><span class="mono" style="font-size:22px;color:#D2321E;padding-top:12px">{d}</span><div><div class="syne" style="font-size:48px;font-weight:700;color:#FAFAF8">{n}</div><div style="font-size:25px;color:#CFCAC1;margin-top:4px">{s}</div></div></div>' for d,n,s in rows3)}
</div>
{mf('ll', True)}
""", bg='#0E0E0E')

# Fri Dec 18, MF, undated pages (planner photo square, stamp)
T['ms-1218-dated'] = S(f"""
<div class="photo" style="left:0;right:0;top:0;height:400px;{ph('planner','50% 60%')}"></div>
<div class="mono red" style="position:absolute;left:80px;top:450px;font-size:28px">Apartment websites</div>
<div class="news" style="position:absolute;left:78px;right:80px;top:510px;font-size:88px;line-height:1;color:#0E0E0E;letter-spacing:-.015em">Is this page<br>from <span class="it red">this year?</span></div>
<div style="position:absolute;left:80px;right:80px;top:720px;height:320px;background:#FFFFFF;border:1.5px solid #DAD6CE;padding:28px 34px">
  <div style="display:flex;justify-content:space-between;align-items:center"><span class="mono" style="font-size:22px;color:#6B665E">Specials</span><span class="ex">Illustrative</span></div>
  <div class="news" style="font-size:44px;color:#0E0E0E;margin-top:18px">Holiday move in special</div>
  <div style="height:16px;background:#E8E4DC;margin-top:22px;width:88%"></div>
  <div style="height:16px;background:#E8E4DC;margin-top:14px;width:72%"></div>
  <div style="height:16px;background:#E8E4DC;margin-top:14px;width:80%"></div>
  <div style="position:absolute;right:40px;bottom:34px;transform:rotate(-5deg);border:5px solid #D2321E;padding:14px 24px;background:rgba(255,255,255,.9)"><span class="mono red" style="font-size:36px;letter-spacing:.14em">Last updated: ?</span></div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1072px;font-size:28px;line-height:1.3;color:#3A3631">No date leaves readers guessing. AI tools may be too.</div>
{mf('sdm')}
""")

# Sat Dec 19, Realtors, situations you handle (black, numbered Bodoni list)
sits = ['A home I inherited', 'A house with tenants in place', 'Buying and selling at once']
T['ms-1219-situations'] = S(f"""
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:28px;color:#D2321E">For agents</div>
<div class="osw" style="position:absolute;left:80px;right:80px;top:160px;font-size:56px;line-height:1.08;color:#FAFAF8;font-weight:500">Clients don’t only ask<br>for “the best.” They<br>describe their situation.</div><div style="position:absolute;right:80px;top:400px"><span class="ex">Examples</span></div>
<div style="position:absolute;left:80px;right:80px;top:470px">
  {''.join(f'<div style="display:grid;grid-template-columns:110px 1fr;align-items:baseline;padding:26px 0;border-top:1px solid rgba(250,250,248,.25)"><span class="bod it red" style="font-size:64px">{i+1:02d}</span><span class="bod it" style="font-size:58px;line-height:1.04;color:#FAFAF8">{s}</span></div>' for i,s in enumerate(sits))}
</div>
<div style="position:absolute;left:80px;right:80px;top:1010px;font-size:30px;line-height:1.32;color:#CFCAC1">Name the ones you’ve actually handled.</div>
{mf('ll', True)}
""", bg='#0E0E0E')

if __name__ == '__main__':
    asyncio.run(render(sys.argv[1:] or None))
