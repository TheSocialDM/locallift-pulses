"""Brand stats series (Dec 7 to 16 2026), SocialDM IG + FB, 1080x1350 at 2x.
Facts from Canva and The Harris Poll brand report (2,827 people, 7 markets), read Dec 3 2026."""
import asyncio, sys
import base
from base import S, foot, ph, T, PH

SRC = 'SOURCE: CANVA AND THE HARRIS POLL'

# 1  Dec 7  photo led, black panel
T['bs1-looks'] = S(f'''
<div class="photo" style="left:0;top:0;width:1080px;height:760px;{ph('c2462015','center 40%')}"></div>
<div style="position:absolute;left:0;top:560px;width:1080px;height:200px;background:linear-gradient(180deg,rgba(14,14,14,0),#0E0E0E)"></div>
<div style="position:absolute;left:0;top:760px;width:1080px;height:590px;background:#0E0E0E"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#FAFAF8;background:rgba(14,14,14,.55);padding:10px 14px">First impressions</div>
<div class="bod" style="position:absolute;left:72px;top:600px;font-size:300px;line-height:1;color:#D2321E">74%</div>
<div class="news" style="position:absolute;left:80px;top:925px;width:900px;font-size:44px;line-height:1.2;color:#FAFAF8">of consumers choose where to shop based on how a brand <span class="it">presents itself visually.</span></div>
<div class="mono" style="position:absolute;left:80px;top:1085px;font-size:23px;color:#CFCAC1">{SRC}</div>
{foot('sdm', True)}
''', bg='#0E0E0E')

# 2  Dec 9  type led comparison, soft white
T['bs2-gap'] = S(f'''
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#0E0E0E">AI content</div>
<div class="syne" style="position:absolute;left:80px;top:140px;width:920px;font-size:76px;font-weight:800;line-height:1.02;letter-spacing:-.02em;color:#0E0E0E">Leaders and consumers see AI differently.</div>
<div style="position:absolute;left:80px;right:80px;top:450px;height:2px;background:#0E0E0E"></div>
<div class="syne" style="position:absolute;left:80px;top:480px;font-size:150px;font-weight:800;line-height:1;letter-spacing:-.04em;color:#0E0E0E">96%</div>
<div style="position:absolute;left:80px;top:650px;width:700px;font-size:34px;line-height:1.3;color:#3A3631">of C-suite leaders believe AI keeps their content on brand.</div>
<div style="position:absolute;left:80px;right:80px;top:770px;height:2px;background:#DAD6CE"></div>
<div class="syne" style="position:absolute;left:80px;top:790px;font-size:150px;font-weight:800;line-height:1;letter-spacing:-.04em;color:#D2321E">74%</div>
<div style="position:absolute;left:80px;top:960px;width:760px;font-size:34px;line-height:1.3;color:#3A3631">of consumers lose interest when content feels overly AI generated.</div>
<div class="mono" style="position:absolute;left:80px;top:1085px;font-size:23px;color:#6B665E">{SRC}</div>
{foot('sdm', False)}
''')

# 3  Dec 11  black, Anton stack
T['bs3-finish'] = S(f'''
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#CFCAC1">Behind the work</div>
<div class="anton" style="position:absolute;left:76px;top:150px;font-size:190px;line-height:.92;color:#FAFAF8">AI drafts.<br><span style="color:#D2321E">People</span><br>finish.</div>
<div style="position:absolute;left:80px;top:720px;width:120px;height:6px;background:#D2321E"></div>
<div style="position:absolute;left:80px;top:770px;display:flex;gap:56px;align-items:flex-start">
 <div style="width:430px"><div class="anton" style="font-size:120px;line-height:1;color:#FAFAF8">49%</div><div style="margin-top:16px;font-size:29px;line-height:1.32;color:#CFCAC1">of creative leaders say their team discards AI output and rebuilds it by hand.</div></div>
 <div style="width:430px"><div class="anton" style="font-size:120px;line-height:1;color:#FAFAF8">57%</div><div style="margin-top:16px;font-size:29px;line-height:1.32;color:#CFCAC1">say a designer has to significantly rework AI output before it is usable.</div></div>
</div>
<div class="mono" style="position:absolute;left:80px;top:1105px;font-size:23px;color:#BDBDBD">{SRC}</div>
{foot('sdm', True)}
''', bg='#0E0E0E')

# 4  Dec 14  soft white, Fraunces outline number, three places
T['bs4-trust'] = S(f'''
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#0E0E0E">Consistency</div>
<div class="fra" style="position:absolute;left:66px;top:120px;font-size:360px;font-weight:900;line-height:1;color:transparent;-webkit-text-stroke:4px #D2321E">85%</div>
<div class="fra" style="position:absolute;left:80px;top:520px;width:900px;font-size:54px;font-weight:400;line-height:1.14;color:#0E0E0E">say a clear, consistent brand image makes them <span class="it" style="color:#D2321E">trust a brand more.</span></div>
<div class="mono" style="position:absolute;left:80px;top:715px;font-size:23px;color:#6B665E">{SRC}</div>
<div style="position:absolute;left:80px;right:80px;top:880px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">
 <div style="border-top:3px solid #0E0E0E;padding-top:18px"><div class="mono" style="font-size:25px;color:#6B665E">Website</div><div style="margin-top:10px;font-size:30px;line-height:1.25;color:#0E0E0E">Photos from this fall</div></div>
 <div style="border-top:3px solid #D2321E;padding-top:18px"><div class="mono" style="font-size:25px;color:#6B665E">Google</div><div style="margin-top:10px;font-size:30px;line-height:1.25;color:#D2321E">Photos from 2023</div></div>
 <div style="border-top:3px solid #D2321E;padding-top:18px"><div class="mono" style="font-size:25px;color:#6B665E">Listing sites</div><div style="margin-top:10px;font-size:30px;line-height:1.25;color:#D2321E">Photos from 2022</div></div>
</div>
<div style="position:absolute;left:80px;top:810px"><span class="ex">Example</span></div>
{foot('sdm', False)}
''')

# 5  Dec 16  red top, office photo bottom
T['bs5-team'] = S(f'''
<div style="position:absolute;left:0;top:0;width:1080px;height:700px;background:#D2321E"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#FAFAF8">Visual workload</div>
<div class="osw" style="position:absolute;left:78px;top:140px;font-size:132px;line-height:.98;color:#FAFAF8">Two in<br>three</div>
<div style="position:absolute;left:80px;top:430px;width:900px;font-size:38px;line-height:1.28;color:#FAFAF8">employees say they are expected to create more visual content than two years ago, even though design is not part of their job.</div>
<div class="mono" style="position:absolute;left:80px;top:620px;font-size:23px;color:#FAFAF8;opacity:.9">{SRC}</div>
<div class="news it" style="position:absolute;left:80px;top:770px;width:900px;font-size:58px;line-height:1.12;color:#FAFAF8">Sound like your leasing<br>office in December?</div>
<div style="position:absolute;left:80px;top:945px;display:flex;flex-wrap:wrap;gap:14px;width:920px">
 <span style="border:2px solid rgba(250,250,248,.45);color:#FAFAF8;font-size:27px;padding:10px 18px">Holiday hours graphic</span>
 <span style="border:2px solid rgba(250,250,248,.45);color:#FAFAF8;font-size:27px;padding:10px 18px">Resident event flyer</span>
 <span style="border:2px solid rgba(250,250,248,.45);color:#FAFAF8;font-size:27px;padding:10px 18px">Pool closing notice</span>
</div>
<div style="position:absolute;left:80px;top:1060px"><span class="ex">Example</span></div>
{foot('sdm', True)}
''', bg='#0E0E0E')

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(device_scale_factor=2)
        await pg.set_viewport_size({'width': 1080, 'height': 1350})
        for name, html in T.items():
            f = base.HTML / f'{name}.html'; f.write_text(html)
            await pg.goto(f.as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=str(base.OUT / f'socialdm-2026-12-{name}.png'))
        await b.close()
    print('ok')
asyncio.run(main())
