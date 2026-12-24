"""LocalLift Signature IG + FB + LinkedIn graphics, Jan 3 to 15 2027. Kit: Instrument Serif, Manrope, Inter Tight."""
import base
from base import T, FD, PH, LG
INK='#121110'; PAPER='#F4EFE6'; GOLD='#B39257'; RED='#B23A2E'; WHITE='#FCFAF5'
def ff(f,file,w=400,st='normal'): return f"@font-face{{font-family:'{f}';src:url('{FD}{file}') format('woff2');font-weight:{w};font-style:{st}}}"
CSS=''.join([ff('IS','instrument-serif-latin-400-normal.woff2'),ff('IS','instrument-serif-latin-400-italic.woff2',400,'italic')]+[ff('MR',f'manrope-latin-{w}-normal.woff2',w) for w in (600,700,800)]+[ff('IT',f'inter-tight-latin-{w}-normal.woff2',w) for w in (400,500,600)])+"""
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:IT;-webkit-font-smoothing:antialiased}
.eb{font-family:MR;font-weight:800;letter-spacing:.3em;font-size:22px;text-transform:uppercase}.h{font-family:IS;font-weight:400;line-height:.98;letter-spacing:-.01em}.h i{font-style:italic}
.p{font-size:32px;line-height:1.42}.url{font-family:MR;font-weight:700;letter-spacing:.24em;font-size:20px}.a{position:absolute}.ph{position:absolute;background-size:cover}"""
def foot(dark,url=True):
    c=PAPER if dark else INK
    return f'<img src="{LG}sig_{"light" if dark else "dark"}.png" class="a" style="height:92px;left:68px;bottom:48px">'+(f'<div class="url a" style="right:72px;bottom:66px;color:{c}">LOCALLIFTSIGNATURE.COM</div>' if url else '')
def P(b,bg): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{background:{bg}}}</style></head><body>{b}</body></html>'
def ph(n,pos='center'): return f"background:url('{PH}{n}.jpg') {pos}/cover"
def eb(t,c=RED,l=72,t2=84,x=''): return f'<div class="eb a" style="left:{l}px;top:{t2}px;color:{c};{x}">{t}</div>'
TAG=lambda t='Example',c='#7b746a':f'<span class="eb" style="font-size:16px;color:{c}">{t}</span>'

# Jan 3 Sun  not doing list, coffee
T['0103']=P(f'''<div class="ph" style="inset:0;{ph('coffee','58% center')}"></div><div class="a" style="inset:0;background:rgba(18,17,16,.28)"></div>
<div class="a" style="left:120px;top:150px;width:840px;background:{WHITE};padding:64px 66px 70px;transform:rotate(-1.6deg);box-shadow:0 40px 80px rgba(0,0,0,.45)">
<div class="eb" style="color:{RED}">First Sunday of 2027</div><div class="h" style="font-size:112px;color:{INK};margin-top:26px">Start with a<br><i>not doing list.</i></div>
<div style="margin-top:40px;font-size:35px;color:{INK}">'''+''.join(f'<div style="display:flex;gap:22px;align-items:center;border-top:2px solid #DDD5C6;padding:22px 0"><span class="h" style="color:{RED};font-size:48px;line-height:.6">&times;</span>{t}</div>' for t in ['Answering email at 11 PM','Saying yes to every coffee','Writing captions in the car'])+f'''</div></div>{foot(True)}''',INK)

# Jan 4 Mon  wait for spring, ranch house
T['0104']=P(f'''<div class="ph" style="left:0;top:560px;width:1080px;height:600px;{ph('ranch','30% 55%')}"></div>
{eb('What sellers ask in January')}
<div class="h a" style="left:72px;top:140px;font-size:138px;color:{INK}">&ldquo;Should we wait<br>for spring?&rdquo;</div>
<div class="p a" style="left:72px;top:448px;color:#2a2725;font-size:36px">Answer with local numbers, not a feeling.</div>
<div class="a" style="right:72px;top:930px;width:470px;background:{INK};color:{PAPER};padding:32px 36px"><div class="eb" style="font-size:17px;color:{GOLD}">Bring three</div><div style="font-size:32px;line-height:1.5;margin-top:12px">Homes for sale nearby<br>Days to go under contract<br>What closed last month</div></div>{foot(False)}''',PAPER)

# Jan 5 Tue  what is vs what could be calendars
def cal(on,c1,bg,line):
    s=''
    for i in range(5): s+=f'<div></div>'
    for d in range(1,32):
        s+=f'<div style="aspect-ratio:1;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:600;background:{GOLD if d in on else "transparent"};color:{INK if d in on else c1}">{d}</div>'
    return f'<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:6px">{s}</div>'
T['0105']=P(f'''<div class="a" style="left:0;top:0;width:540px;height:1350px;background:{PAPER}"></div><div class="a" style="left:540px;top:0;width:540px;height:1350px;background:{INK}"></div>
<div class="a" style="left:72px;top:84px;width:420px"><div class="eb" style="color:{RED}">What is</div><div class="h" style="font-size:88px;margin-top:26px;color:{INK}">Posted twice.<br><i>Then showings happened.</i></div></div>
<div class="a" style="left:596px;top:84px;width:430px"><div class="eb" style="color:{GOLD}">What could be</div><div class="h" style="font-size:88px;margin-top:26px;color:{PAPER}">Showings happened.<br><i>So did the posts.</i></div></div>
<div class="a" style="left:60px;top:600px;width:420px"><div class="eb" style="font-size:18px;color:#7b746a;margin-bottom:18px">January 2027</div>{cal([4,6],'#8d857a',PAPER,'#ddd')}</div>
<div class="a" style="left:598px;top:600px;width:420px"><div class="eb" style="font-size:18px;color:#a59c8d;margin-bottom:18px">January 2027</div>{cal([4,6,8,11,13,15,18,20,22,25,27,29],'#a59c8d',INK,'#333')}</div>
<div class="a" style="left:72px;top:1108px">{TAG('Example calendars')}</div>
<img src="{LG}sig_dark.png" class="a" style="height:92px;left:68px;bottom:48px"><div class="url a" style="right:62px;bottom:66px;color:{PAPER}">LOCALLIFTSIGNATURE.COM</div>''',PAPER)

# Jan 6 Wed  title reps, papers
T['0106']=P(f'''<div class="ph" style="left:0;top:0;width:1080px;height:560px;{ph('papers','40% center')}"></div>
<div class="a" style="left:72px;top:430px;width:936px;background:{WHITE};padding:36px 42px;box-shadow:0 24px 60px rgba(40,30,10,.22)"><div style="display:flex;justify-content:space-between"><span class="eb" style="font-size:18px;color:{RED}">What is an easement?</span>{TAG('Sample post')}</div><div style="font-size:35px;line-height:1.38;color:{INK};margin-top:16px">Someone else&rsquo;s right to use part of a property, like a utility company reaching its lines. It can show up in the title report.</div></div>
<div class="eb a" style="left:72px;top:760px;color:{RED}">For title reps</div>
<div class="h a" style="left:72px;top:808px;font-size:120px;color:{INK}">Explain one line<br><i>of the title report.</i></div>
<div class="p a" style="left:72px;top:1075px;width:930px;color:#2a2725">One plain answer a week gives agents something to forward.</div>{foot(False)}''',PAPER)

# Jan 7 Thu  video, gimbal
T['0107']=P(f'''<div class="ph" style="right:0;top:0;width:640px;height:1350px;{ph('gimbal','46% center')}"></div><div class="a" style="left:0;top:0;width:470px;height:1350px;background:{INK}"></div>
{eb('Short video',GOLD)}
<div class="h a" style="left:72px;top:190px;font-size:158px;color:{PAPER};width:620px;text-shadow:0 2px 26px rgba(0,0,0,.35)">Film<br>the walk.<br><i>Skip the script.</i></div>
<div class="a" style="left:72px;top:900px;width:350px;color:{PAPER};font-size:31px;line-height:1.35"><div style="border-top:2px solid {GOLD};padding:16px 0">Start at the front door</div><div style="border-top:2px solid {GOLD};padding:16px 0">Say what you would tell a friend</div><div style="border-top:2px solid {GOLD};padding:16px 0">Stop at one minute</div></div>
<img src="{LG}sig_light.png" class="a" style="height:92px;left:68px;bottom:48px"><div class="url a" style="right:56px;bottom:66px;color:#fff;text-shadow:0 1px 10px rgba(0,0,0,.8)">LOCALLIFTSIGNATURE.COM</div>''',INK)

# Jan 8 Fri  quiet open house, porch
T['0108']=P(f'''<div class="ph" style="left:72px;top:72px;width:936px;height:620px;{ph('porch','62% center')}"></div>
<div class="a" style="left:116px;top:116px;background:{RED};color:#fff;padding:18px 26px"><span class="eb" style="font-size:20px">Open house, 0 for 2 hours</span></div>
<div class="h a" style="left:72px;top:745px;font-size:132px;color:{INK}">Quiet open house?<br><i>Useful afternoon.</i></div>
<div class="p a" style="left:72px;top:1030px;width:930px;color:#2a2725">Film the kitchen, call five neighbors, write down the questions you wish someone had asked.</div>{foot(False)}''',PAPER)

# Jan 9 Sat  car
T['0109']=P(f'''<div class="ph" style="inset:0;{ph('car','18% center')}"></div><div class="a" style="inset:0;background:linear-gradient(180deg,rgba(18,17,16,.82) 0%,rgba(18,17,16,.35) 42%,rgba(18,17,16,.1) 62%,rgba(18,17,16,.9) 100%)"></div>
{eb('Saturday, second office',"#E6D3A8")}
<div class="h a" style="left:72px;top:140px;font-size:150px;color:{PAPER}">Lockbox. Snacks.<br><i>Backup shoes.</i></div>
<div class="p a" style="left:72px;top:1075px;color:{PAPER};font-size:36px">Every agent&rsquo;s car says the same thing: come prepared.</div>{foot(True)}''',INK)

# Jan 10 Sun  box dog
T['0110']=P(f'''<div class="ph" style="left:0;top:470px;width:1080px;height:690px;{ph('boxdog','62% 60%')}"></div>
{eb('The real decision maker')}
<div class="h a" style="left:72px;top:140px;white-space:nowrap;font-size:138px;color:{INK}">The dog has already<br><i>picked a room.</i></div>{foot(False)}''','#E9E2DA')

# Jan 11 Mon  free AI report card
T['0111']=P(f'''{eb('Free AI Visibility Report',GOLD)}
<div class="h a" style="left:72px;top:140px;font-size:128px;color:{PAPER}">Ask Google&rsquo;s AI for<br>an agent near you.<br><i style="color:#E6D3A8">Who does it name?</i></div>
<div class="a" style="left:72px;top:610px;width:936px;background:{PAPER};padding:44px 50px;color:{INK}"><div style="display:flex;justify-content:space-between;border-bottom:3px solid {INK};padding-bottom:20px"><span class="eb">Your report</span>{TAG('Sample, not a real agent')}</div>
'''+''.join(f'<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #DDD5C6;padding:26px 0"><span style="font-size:36px">{a}</span><span class="h" style="font-size:54px;color:{c}"><i>{b}</i></span></div>' for a,b,c in [('Does it name you?','Not yet',RED),('Who comes up instead?','Three agents',INK),('What to work on first','Three fixes',INK)])+f'''</div>
<div class="p a" style="left:72px;top:1090px;color:#cfc8bc">Free, and back within one business day.</div>{foot(True)}''',INK)

# Jan 12 Tue  farm, aerial
T['0112']=P(f'''<div class="a" style="left:0;top:0;width:1080px;height:800px;overflow:hidden"><div class="ph" style="right:0;bottom:0;width:2160px;height:2700px;filter:grayscale(1) contrast(1.05);{ph('aerial')}"></div></div>
<svg class="a" style="left:0;top:0" width="1080" height="800">'''+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED}" fill-opacity=".9" stroke="#fff" stroke-width="5"/>' for x,y,r in [(215,325,20),(250,615,20),(850,240,20),(905,425,20),(935,665,20)])+f'''</svg>
<div class="eb a" style="left:72px;top:72px;background:{INK};color:{PAPER};padding:16px 22px;font-size:20px">Your farm, this week</div>
<div class="h a" style="left:72px;top:840px;white-space:nowrap;font-size:108px;color:{INK}">They saw an agent&rsquo;s post.<br><i style="color:{RED}">Was it yours?</i></div>
<div class="p a" style="left:72px;top:1085px;color:#2a2725;font-size:31px">12 local topics a month, written and designed for you. $199 a month.</div>{foot(False)}''',PAPER)

# Jan 13 Wed  strike words
w=['Stunning!','Must see!','Dream home!','Won&rsquo;t last!']
T['0113']=P(f'''{eb('Listing descriptions')}
<div class="a" style="left:72px;top:130px">'''+''.join(f'<div class="h" style="font-size:{s}px;color:#B9B0A1;line-height:1.02;position:relative;display:table">{t}<span style="position:absolute;left:-8px;right:-14px;top:54%;height:8px;background:{RED}"></span></div>' for t,s in zip(w,(150,150,150,150)))+f'''</div>
<div class="a" style="left:0;top:800px;width:1080px;height:360px;background:{INK}"></div>
<div class="eb a" style="left:72px;top:848px;color:{GOLD}">Say what you saw</div>
<div class="h a" style="left:72px;top:898px;font-size:104px;color:{PAPER}"><i>Morning sun lands<br>on the kitchen table.</i></div>{foot(False)}''',PAPER)

# Jan 14 Thu  three homes then price
cd=[('Sold','14 days','The proof'),('Under contract','6 days','The pace'),('Still for sale','61 days','The warning')]
T['0114']=P(f'''<div class="ph" style="left:0;top:0;width:1080px;height:1350px;background:url('{PH}aerial.jpg') 70% 0/auto 125%"></div><div class="a" style="inset:0;background:linear-gradient(180deg,rgba(18,17,16,.88) 0%,rgba(18,17,16,.62) 45%,rgba(18,17,16,.75) 100%)"></div>
{eb('The pricing talk',"#E6D3A8")}
<div class="h a" style="left:72px;top:140px;white-space:nowrap;font-size:142px;color:{PAPER}">Show three homes.<br><i>Then say the price.</i></div>
<div class="a" style="left:72px;right:72px;top:590px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px">'''+''.join(f'<div style="background:{WHITE};padding:36px 28px 34px;height:400px;display:flex;flex-direction:column;color:{INK}"><div class="eb" style="font-size:16px;letter-spacing:.16em;color:{RED}">{a}</div><div class="h" style="font-size:92px;margin-top:30px">{b.split()[0]}</div><div style="font-size:28px;color:#6b645a">days on market</div><div class="h" style="font-size:46px;margin-top:auto"><i>{c}</i></div></div>' for a,b,c in cd)+f'''</div>
<div class="a" style="left:72px;top:1030px">{TAG('Example numbers','#E6D3A8')}</div>{foot(True)}''',INK)

# Jan 15 Fri  rates question, phone woman / messages
T['0115']=P(f'''<div class="ph" style="right:0;top:0;width:470px;height:1160px;{ph('phonewoman','46% center')}"></div>
{eb('Know who to call')}
<div class="h a" style="left:72px;top:150px;font-size:132px;color:{INK};width:520px">&ldquo;What are rates doing?&rdquo;</div>
<div class="a" style="left:72px;top:620px;width:660px;background:{INK};color:{PAPER};border-radius:30px 30px 30px 6px;padding:34px 38px;font-size:35px;line-height:1.38;box-shadow:0 24px 50px rgba(0,0,0,.25)">Good question for a lender. I&rsquo;ll introduce you to one I trust today, and we can look at homes once you have a number.</div>
<div class="a" style="left:72px;top:920px">{TAG('Example reply')}</div>
<div class="p a" style="left:72px;top:985px;width:480px;color:#2a2725">The right introduction is an answer too.</div>{foot(False)}''',PAPER)
