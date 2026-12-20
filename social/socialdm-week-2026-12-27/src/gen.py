"""SocialDM IG + FB graphics, Dec 27 to 30 2026. Same system as socialdm-week-2026-12-20:
black, paper, red #D2321E, Bodoni / Newsreader / Fraunces / Anton / DM Mono, SocialDM logo footer. Type led week (no people)."""
import asyncio
import base
from base import S, foot, ph, T

# Dec 27 Sun  bio check  (paper, profile mock card)
T['x1-bio'] = S(f'''
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#0E0E0E">Before January</div>
<div class="bod" style="position:absolute;left:76px;top:150px;width:930px;font-size:92px;line-height:1.04;color:#0E0E0E">Read your bio like <span class="it red">a stranger would.</span></div>
<div style="position:absolute;left:80px;right:80px;top:470px;background:#FFFFFF;border:2px solid #DAD6CE;padding:40px 44px">
 <div style="display:flex;align-items:center;gap:26px">
  <div style="width:96px;height:96px;border-radius:50%;background:#E8E4DC;border:3px solid #D2321E"></div>
  <div><div style="font-size:34px;font-weight:700;color:#0E0E0E">Your Business Name</div><div class="mono" style="font-size:20px;color:#6B665E;margin-top:6px">Profile bio</div></div>
 </div>
 <div class="news" style="margin-top:28px;font-size:34px;line-height:1.35;color:#0E0E0E">What you do, in plain words.<br>Where you do it.<br><span style="color:#D2321E;text-decoration:underline">one link that still works</span></div>
</div>
<div style="position:absolute;left:80px;right:80px;top:890px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">
 <div style="border-top:3px solid #0E0E0E;padding-top:16px"><div class="mono" style="font-size:24px;color:#D2321E">01</div><div style="margin-top:8px;font-size:30px;line-height:1.25;color:#0E0E0E">What you do</div></div>
 <div style="border-top:3px solid #0E0E0E;padding-top:16px"><div class="mono" style="font-size:24px;color:#D2321E">02</div><div style="margin-top:8px;font-size:30px;line-height:1.25;color:#0E0E0E">Where you are</div></div>
 <div style="border-top:3px solid #0E0E0E;padding-top:16px"><div class="mono" style="font-size:24px;color:#D2321E">03</div><div style="margin-top:8px;font-size:30px;line-height:1.25;color:#0E0E0E">A link you tested today</div></div>
</div>
<div style="position:absolute;left:80px;top:1060px"><span class="ex">Example</span></div>
{foot('sdm', False)}
''')

# Dec 28 Mon  pinned post  (black, oversized Anton date, red rule)
T['x2-pinned'] = S(f'''
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#CFCAC1">Pinned posts</div>
<div class="bod it" style="position:absolute;left:66px;top:130px;font-size:300px;line-height:1;color:#D2321E">July?</div>
<div class="bod" style="position:absolute;left:76px;top:480px;width:930px;font-size:84px;line-height:1.05;color:#FAFAF8">Check what is <span class="it">still pinned</span> to the top of your page.</div>
<div style="position:absolute;left:80px;top:800px;width:120px;height:6px;background:#D2321E"></div>
<div class="news" style="position:absolute;left:80px;top:850px;width:900px;font-size:40px;line-height:1.3;color:#CFCAC1">A summer promo or an expired special is the first thing a new visitor reads. Swap it for something true in January.</div>
{foot('sdm', True)}
''', bg='#0E0E0E')

# Dec 29 Tue  holiday auto reply  (red top, phone message bubble)
T['x3-autoreply'] = S(f'''
<div style="position:absolute;left:0;top:0;width:1080px;height:560px;background:#D2321E"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#FAFAF8">Messages</div>
<div class="bod" style="position:absolute;left:76px;top:150px;width:940px;font-size:84px;line-height:1.05;color:#FAFAF8">Closed New Year's Day?<br><span class="it" style="color:#0E0E0E">Say so in the reply.</span></div>
<div style="position:absolute;left:80px;top:470px;width:780px;background:#FFFFFF;border-radius:36px 36px 36px 8px;padding:38px 42px;box-shadow:0 20px 50px rgba(0,0,0,.18)">
 <div class="news" style="font-size:36px;line-height:1.32;color:#0E0E0E">Thanks for your message! Our office is closed January 1. We will reply on January 2. For tours, this link books a time:</div>
 <div class="mono" style="margin-top:16px;font-size:22px;color:#D2321E">yourwebsite.com/tour</div>
</div>
<div class="news" style="position:absolute;left:80px;top:890px;width:900px;font-size:36px;line-height:1.3;color:#0E0E0E">An instant reply with your hours and one next step keeps a message from going unanswered over the holiday.</div>
<div style="position:absolute;left:80px;top:1060px"><span class="ex">Example</span></div>
{foot('sdm', False)}
''')

# Dec 30 Wed  first week of January scheduled  (paper calendar grid)
days = [('Fri','1',''),('Sat','2',''),('Sun','3',''),('Mon','4','Post'),('Tue','5',''),('Wed','6','Post'),('Thu','7','')]
cells = ''.join(
    f'<div style="border:2px solid {"#D2321E" if t else "#DAD6CE"};background:{"#D2321E" if t else "#FFFFFF"};height:200px;padding:16px">'
    f'<div class="mono" style="font-size:20px;color:{"#FAFAF8" if t else "#6B665E"}">{d}</div>'
    f'<div class="fra" style="font-size:64px;font-weight:600;line-height:1.1;color:{"#FAFAF8" if t else "#0E0E0E"}">{n}</div>'
    f'<div class="mono" style="font-size:18px;color:#FAFAF8">{t}</div></div>' for d, n, t in days)
T['x4-january'] = S(f'''
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:#0E0E0E">January 2027</div>
<div class="fra" style="position:absolute;left:80px;top:150px;width:920px;font-size:84px;font-weight:400;line-height:1.06;color:#0E0E0E">Schedule your first January posts <span class="it red">before you log off.</span></div>
<div style="position:absolute;left:80px;right:80px;top:540px;display:grid;grid-template-columns:repeat(7,1fr);gap:10px">{cells}</div>
<div class="news" style="position:absolute;left:80px;top:810px;width:900px;font-size:38px;line-height:1.3;color:#0E0E0E">Two posts, written now, so the new year does not start with a quiet feed.</div>
<div style="position:absolute;left:80px;top:1010px"><span class="ex">Example</span></div>
{foot('sdm', False)}
''')

if __name__ == '__main__':
    asyncio.run(base.render())
