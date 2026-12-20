"""SocialDM IG + FB graphics, Dec 20 to 26 2026 (replaces plain Pexels photo posts).
Same system as socialdm-brand-stats-2026-12: black, paper, red #D2321E, Bodoni / Newsreader / Anton / Fraunces / DM Mono, SocialDM ring logo footer."""
import asyncio
import base
from base import S, foot, ph, T

# Dec 20  holiday hours  (dark)
T['w1-hours'] = S(f'''
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#CFCAC1">Holiday hours</div>
<div class="bod" style="position:absolute;left:76px;top:150px;width:940px;font-size:96px;line-height:1.05;color:#FAFAF8">Closed on the 25th?<br><span class="it red">Tell Google first.</span></div>
<div style="position:absolute;left:80px;top:390px;width:120px;height:6px;background:#D2321E"></div>
<div class="news" style="position:absolute;left:80px;top:430px;width:880px;font-size:38px;line-height:1.3;color:#CFCAC1">Special hours take a couple of minutes on your Google profile, and they keep you from showing as open when you are not.</div>
<div style="position:absolute;left:80px;right:80px;top:760px;border-top:2px solid rgba(255,255,255,.22)">
 <div style="display:flex;justify-content:space-between;padding:26px 0;border-bottom:2px solid rgba(255,255,255,.22)"><span class="mono" style="font-size:28px;color:#FAFAF8">Thu Dec 24</span><span class="mono" style="font-size:28px;color:#CFCAC1">Closing early</span></div>
 <div style="display:flex;justify-content:space-between;padding:26px 0;border-bottom:2px solid rgba(255,255,255,.22)"><span class="mono" style="font-size:28px;color:#FAFAF8">Fri Dec 25</span><span class="mono" style="font-size:28px;color:#D2321E">Closed</span></div>
 <div style="display:flex;justify-content:space-between;padding:26px 0;border-bottom:2px solid rgba(255,255,255,.22)"><span class="mono" style="font-size:28px;color:#FAFAF8">Fri Jan 1</span><span class="mono" style="font-size:28px;color:#D2321E">Closed</span></div>
</div>
<div style="position:absolute;left:80px;top:1090px"><span class="ex">Example</span></div>
{foot('sdm', True)}
''', bg='#0E0E0E')

# Dec 21  listing photos  (photo top, paper panel)
T['w2-photos'] = S(f'''
<div class="photo" style="left:0;top:0;width:1080px;height:620px;{ph('balconies','center 40%')}"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#FAFAF8;background:rgba(14,14,14,.55);padding:10px 14px">Listing photos</div>
<div class="bod" style="position:absolute;left:76px;top:675px;width:930px;font-size:70px;line-height:1.06;color:#0E0E0E">Your next listing photo needs <span class="it red">daylight,</span> not a shoot.</div>
<div style="position:absolute;left:80px;right:80px;top:950px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">
 <div style="border-top:3px solid #0E0E0E;padding-top:16px"><div class="mono" style="font-size:24px;color:#D2321E">01</div><div style="margin-top:8px;font-size:30px;line-height:1.25;color:#0E0E0E">Open the curtains</div></div>
 <div style="border-top:3px solid #0E0E0E;padding-top:16px"><div class="mono" style="font-size:24px;color:#D2321E">02</div><div style="margin-top:8px;font-size:30px;line-height:1.25;color:#0E0E0E">Shoot from the doorway at chest height</div></div>
 <div style="border-top:3px solid #0E0E0E;padding-top:16px"><div class="mono" style="font-size:24px;color:#D2321E">03</div><div style="margin-top:8px;font-size:30px;line-height:1.25;color:#0E0E0E">Label models as models</div></div>
</div>
{foot('sdm', False)}
''')

# Dec 23  small moments  (red top, black bottom)
T['w3-moments'] = S(f'''
<div style="position:absolute;left:0;top:0;width:1080px;height:800px;background:#D2321E"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#FAFAF8">Content ideas</div>
<div class="bod" style="position:absolute;left:76px;top:150px;width:940px;font-size:120px;line-height:1.02;color:#FAFAF8">Small moments.<br><span class="it" style="color:#0E0E0E">Real posts.</span></div>
<div class="news" style="position:absolute;left:80px;top:640px;width:900px;font-size:36px;line-height:1.25;color:#FAFAF8">Real moments often feel more trustworthy than a polished promo.</div>
<div class="news it" style="position:absolute;left:80px;top:850px;font-size:50px;line-height:1.1;color:#FAFAF8">Worth a post this week:</div>
<div style="position:absolute;left:80px;top:940px;display:flex;flex-wrap:wrap;gap:14px;width:920px">
 <span style="border:2px solid rgba(250,250,248,.45);color:#FAFAF8;font-size:28px;padding:10px 18px">Lobby lights going up</span>
 <span style="border:2px solid rgba(250,250,248,.45);color:#FAFAF8;font-size:28px;padding:10px 18px">First coffee before opening</span>
 <span style="border:2px solid rgba(250,250,248,.45);color:#FAFAF8;font-size:28px;padding:10px 18px">Package room after the rush</span>
</div>
{foot('sdm', True)}
''', bg='#0E0E0E')

# Dec 25  Christmas  (photo top, black panel)
T['w4-christmas'] = S(f'''
<div class="photo" style="left:0;top:0;width:1080px;height:820px;{ph('table','center 45%')}"></div>
<div style="position:absolute;left:0;top:520px;width:1080px;height:300px;background:linear-gradient(180deg,rgba(14,14,14,0),#0E0E0E)"></div>
<div style="position:absolute;left:0;top:820px;width:1080px;height:530px;background:#0E0E0E"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#FAFAF8;background:rgba(14,14,14,.55);padding:10px 14px">December 25</div>
<div class="bod it" style="position:absolute;left:74px;top:690px;font-size:118px;line-height:1;color:#FAFAF8">Merry <span class="red">Christmas</span></div>
<div class="news" style="position:absolute;left:80px;top:905px;width:900px;font-size:44px;line-height:1.2;color:#CFCAC1">From our table to yours, with thanks for a great year.</div>
<div class="mono" style="position:absolute;left:80px;top:1045px;font-size:23px;color:#CFCAC1">The SocialDM and LocalLift</div>
{foot('sdm', True)}
''', bg='#0E0E0E')

# Dec 26  customer questions  (paper)
T['w5-questions'] = S(f'''
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#0E0E0E">AI answers</div>
<div class="fra" style="position:absolute;right:70px;top:110px;font-size:360px;font-weight:900;line-height:1;color:transparent;-webkit-text-stroke:4px #D2321E">?</div>
<div class="fra" style="position:absolute;left:80px;top:170px;width:720px;font-size:72px;font-weight:400;line-height:1.08;color:#0E0E0E">List every question customers asked you in 2026.</div>
<div class="fra it" style="position:absolute;left:80px;top:440px;width:900px;font-size:60px;font-weight:400;line-height:1.1;color:#D2321E">Then find each answer on your website.</div>
<div style="position:absolute;left:80px;right:80px;top:660px;border-top:3px solid #0E0E0E">
 <div style="padding:24px 0;border-bottom:2px solid #DAD6CE;font-size:34px;color:#0E0E0E">How much does it cost to start?</div>
 <div style="padding:24px 0;border-bottom:2px solid #DAD6CE;font-size:34px;color:#0E0E0E">Is parking included?</div>
 <div style="padding:24px 0;border-bottom:2px solid #DAD6CE;font-size:34px;color:#0E0E0E">What happens after I sign?</div>
</div>
<div style="position:absolute;left:80px;top:1020px"><span class="ex">Example</span></div>
{foot('sdm', False)}
''')

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(device_scale_factor=2)
        await pg.set_viewport_size({'width': 1080, 'height': 1350})
        for name, html in T.items():
            f = base.HTML / f'{name}.html'; f.write_text(html)
            await pg.goto(f.as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=str(base.OUT / f'socialdm-2026-12-{name}.png'))
        await b.close()
    print('ok')
asyncio.run(main())
