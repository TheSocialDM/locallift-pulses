"""SocialDM IG + FB (and some LinkedIn) graphics, Dec 31 2026 to Jan 15 2027. House system from base.py."""
import base
from base import S, foot, ph, T
INK='#0E0E0E'; PAP='#FAFAF8'; RED='#D2321E'; SOFT='#CFCAC1'
def eye(t,c=INK,extra=''): return f'<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:{c};{extra}">{t}</div>'
def ex(top,left=80,t='Example'): return f'<div style="position:absolute;left:{left}px;top:{top}px"><span class="ex">{t}</span></div>'

# Dec 31  countdown, black, type as the picture
rows=[('5','tabs still open'),('4','captions in drafts'),('3','chargers, none of them yours'),('2','coffees, both cold'),('1','year, done')]
T['1231']=S(f'''{eye("New Year's Eve",SOFT)}
<div class="bod" style="position:absolute;left:76px;top:140px;width:960px;white-space:nowrap;font-size:88px;line-height:1.05;color:{PAP}">The office countdown.</div>
<div style="position:absolute;left:80px;right:80px;top:290px">'''+''.join(f'<div style="display:flex;align-items:center;border-top:2px solid rgba(255,255,255,.22);height:{152}px"><div class="fra" style="width:170px;font-size:128px;font-weight:600;line-height:1;color:{RED if n!="1" else PAP}">{n}</div><div class="news{" it" if n=="1" else ""}" style="font-size:{46 if n!="1" else 62}px;color:{PAP}">{t}</div></div>' for n,t in rows)+f'''</div>{foot('sdm',True)}''',bg=INK)

# Jan 1  full bleed photo
T['0101']=S(f'''<div class="photo" style="inset:0;{ph('lake','62% center')}"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,14,.30) 0%,rgba(14,14,14,0) 34%,rgba(14,14,14,.25) 60%,rgba(14,14,14,.88) 100%)"></div>
{eye('January 1',PAP)}
<div class="bod" style="position:absolute;left:68px;top:140px;font-size:236px;line-height:.92;color:{PAP}">Hello,<br><span class="it">2027.</span></div>
<div class="news" style="position:absolute;left:80px;top:1010px;width:900px;font-size:44px;line-height:1.25;color:{PAP}">A clean calendar, and a lot of good people to share it with.</div>
{foot('sdm',True)}''',bg=INK)

# Jan 2  expired special, red field with tag
T['0102']=S(f'''{eye('Expired specials',PAP)}
<div class="bod" style="position:absolute;left:76px;top:150px;width:940px;font-size:112px;line-height:1.02;color:{PAP}">The tree is down.<br><span class="it" style="color:{INK}">Is the old special?</span></div>
<div style="position:absolute;left:150px;top:620px;width:780px;height:330px;background:{PAP};transform:rotate(-4deg);clip-path:polygon(110px 0,100% 0,100% 100%,110px 100%,0 50%)">
 <div style="position:absolute;left:96px;top:145px;width:40px;height:40px;border-radius:50%;background:{RED}"></div>
 <div style="position:absolute;left:190px;top:56px;color:{INK}"><div class="mono" style="font-size:24px;color:#6B665E">Year end special</div><div class="fra" style="font-size:84px;font-weight:600;line-height:1.1;margin-top:14px">Ends 12.31</div><div class="mono" style="font-size:24px;color:#6B665E;margin-top:16px">Still online January 2</div></div>
 <div style="position:absolute;left:180px;top:150px;width:470px;height:9px;background:{RED};transform:rotate(-5deg)"></div>
</div>
{ex(1010).replace('class="ex"','class="ex" style="background:#0E0E0E"')}
<div class="foot"><img src="{base.LG}socialdm-reversed.png" style="height:112px;display:block;filter:brightness(0) invert(1)"><span class="url" style="color:{PAP}">THESOCIALDM.COM</span></div>''',bg=RED)

# Jan 3  one evening timeline, paper
tl=[('7:10','Sees a reel and saves it'),('7:14','Opens Google Maps'),('7:19','Reads the newest reviews'),('7:26','Asks an AI assistant about pets'),('7:31','Looks for a tour time')]
T['0103']=S(f'''{eye('Renter journey')}
<div class="bod" style="position:absolute;left:76px;top:145px;width:930px;white-space:nowrap;font-size:90px;line-height:1.08;color:{INK}">One renter, one couch,<br><span class="it red">twenty one minutes.</span></div>
<div style="position:absolute;left:112px;top:475px;width:4px;height:496px;background:{RED}"></div>
<div style="position:absolute;left:80px;right:80px;top:440px">'''+''.join(f'<div style="display:flex;align-items:center;height:113px"><div style="width:68px;display:flex;justify-content:center"><div style="width:28px;height:28px;border-radius:50%;background:{RED if i==4 else PAP};border:5px solid {RED}"></div></div><div class="fra" style="width:210px;margin-left:24px;font-size:60px;font-weight:600">{a}</div><div style="font-size:35px;color:{INK}">{b}</div></div>' for i,(a,b) in enumerate(tl))+f'''</div>
{ex(1050)}{foot('sdm',False)}''')

# Jan 4  Weekly Pulse page mock, LocalLift
bar=lambda w,c='#DAD6CE',h=16,m=14:f'<div style="width:{w}%;height:{h}px;background:{c};margin-top:{m}px"></div>'
T['0104']=S(f'''{eye('Inside LocalLift',SOFT)}
<div class="bod" style="position:absolute;left:76px;top:145px;width:940px;font-size:104px;line-height:1.02;color:{PAP}">One page.<br><span class="it red">One next step.</span></div>
<div style="position:absolute;left:200px;top:470px;width:680px;height:640px;background:{PAP};transform:rotate(-2.5deg);box-shadow:0 40px 90px rgba(0,0,0,.6);padding:44px 48px;color:{INK}">
 <div style="display:flex;justify-content:space-between;align-items:baseline"><div class="bod" style="font-size:46px">Weekly Pulse</div><div class="mono" style="font-size:18px;color:{RED}">Example page</div></div>
 <div style="height:4px;background:{INK};margin-top:18px"></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-top:26px">'''+''.join(f'<div><div class="mono" style="font-size:19px;color:#6B665E">{n}</div><svg viewBox="0 0 170 90" style="width:100%;margin-top:14px"><polyline points="{p}" fill="none" stroke="{RED if n=="Maps" else INK}" stroke-width="6"/></svg>{bar(100)}{bar(70)}</div>' for n,p in [('Search','0,70 34,62 68,66 102,44 136,40 170,22'),('Maps','0,60 34,64 68,40 102,46 136,24 170,14'),('AI answers','0,74 34,74 68,58 102,58 136,40 170,40')])+f'''</div>
 <div style="margin-top:40px;background:{INK};color:{PAP};padding:28px 32px"><div class="mono" style="font-size:19px;color:#ff8a78">This week's next step</div><div class="news" style="font-size:36px;line-height:1.2;margin-top:10px">Put the pet policy on the website in plain words.</div></div>
</div>{foot('ll',True)}''',bg=INK)

# Jan 5  The Work: Montage, real photo
T['0105']=S(f'''<div class="photo" style="left:0;top:0;width:1080px;height:700px;{ph('montage','40% 60%')}"></div>
<div class="mono" style="position:absolute;left:80px;top:80px;font-size:24px;color:{PAP};background:rgba(14,14,14,.62);padding:10px 14px">The Work / Montage, Tigard</div>
<div style="position:absolute;left:0;top:700px;width:12px;height:650px;background:{RED}"></div>
<div class="fra" style="position:absolute;left:80px;top:735px;font-size:210px;font-weight:600;line-height:1;color:{RED}">1st</div>
<div class="bod" style="position:absolute;left:440px;top:762px;width:580px;font-size:58px;line-height:1.08;color:{INK}">on Google Maps, <span class="it">at its own front door.</span></div>
<div class="news" style="position:absolute;left:80px;top:985px;width:920px;font-size:34px;line-height:1.35;color:{INK}">For the search &ldquo;apartments for rent tigard or&rdquo;, as of October 23, 2026. Seven months after opening.</div>
{foot('sdm',False)}''')

# Jan 6  receipt, total monthly cost
rc=[('Rent','1,850'),('Trash','25'),('Pest control','5'),('Package lockers','15'),('Parking, required','75')]
T['0106']=S(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:#E8E4DC"></div>{eye('Rent vs real cost')}
<div class="bod" style="position:absolute;left:76px;top:145px;width:940px;font-size:96px;line-height:1.03;color:{INK}">The rent is not <span class="it red">the whole number.</span></div>
<div style="position:absolute;left:210px;top:410px;width:660px;background:#fff;padding:44px 50px 56px;box-shadow:0 30px 60px rgba(60,50,30,.18);color:{INK};clip-path:polygon(0 0,100% 0,100% 97%,95% 100%,90% 97%,85% 100%,80% 97%,75% 100%,70% 97%,65% 100%,60% 97%,55% 100%,50% 97%,45% 100%,40% 97%,35% 100%,30% 97%,25% 100%,20% 97%,15% 100%,10% 97%,5% 100%,0 97%)">
 <div class="mono" style="font-size:22px;text-align:center;color:#6B665E">Example, one month</div>'''+''.join(f'<div class="mono" style="letter-spacing:.04em;text-transform:none;display:flex;justify-content:space-between;font-size:32px;margin-top:24px"><span>{a}</span><span>${b}</span></div>' for a,b in rc)+f'''
 <div style="border-top:4px dashed {INK};margin-top:30px"></div>
 <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:22px"><span class="news" style="font-size:40px">What it costs</span><span class="fra" style="font-size:84px;font-weight:600;color:{RED}">$1,970</span></div></div>
<div class="news" style="position:absolute;left:80px;top:1085px;width:920px;font-size:35px;line-height:1.3;color:{INK};text-align:center">Show the full monthly cost early, in every place you list.</div>{foot('sdm',False)}''')

# Jan 7  AI shortlist chat
T['0107']=S(f'''{eye('Inside LocalLift')}
<div class="bod" style="position:absolute;left:76px;top:145px;width:940px;white-space:nowrap;font-size:92px;line-height:1.06;color:{INK}">Mentioned is nice.<br><span class="it red">Recommended is better.</span></div>
<div style="position:absolute;right:80px;top:435px;width:640px;background:{INK};color:{PAP};border-radius:34px 34px 8px 34px;padding:30px 36px;font-size:33px;line-height:1.35">Pet friendly apartments near downtown with parking. Which one would you pick?</div>
<div style="position:absolute;left:80px;top:690px;width:800px;background:#fff;border:2px solid #DAD6CE;border-radius:34px 34px 34px 8px;padding:34px 40px;font-size:33px;line-height:1.4;color:{INK}">
 <div style="background:#FBE3DF;border-left:8px solid {RED};padding:16px 22px;margin:0 0 20px"><b>Community A</b> is the best fit. It lists its pet policy, parking and current special.</div>
 <div style="color:#6B665E;padding:0 22px">Community B and Community C are also in the area.</div></div>
{ex(1080)}{foot('ll',False)}''')

# Jan 8  January movers, photo + black
T['0108']=S(f'''<div class="photo" style="left:0;top:0;width:1080px;height:790px;{ph('moving','60% center')}"></div>
<div class="mono" style="position:absolute;left:80px;top:712px;font-size:24px;color:{PAP};background:rgba(14,14,14,.78);padding:10px 14px">January movers</div>
<div class="bod" style="position:absolute;left:76px;top:835px;width:940px;font-size:88px;line-height:1.04;color:{PAP}">A January move <span class="it" style="color:#F0523C">usually has a date on it.</span></div>
<div class="news" style="position:absolute;left:80px;top:1045px;width:920px;font-size:36px;line-height:1.3;color:{SOFT}">Can a renter see what is ready, and when, without calling?</div>
{foot('sdm',True)}''',bg=INK)

# Jan 9  arrival, split photo
T['0109']=S(f'''<div class="photo" style="right:0;top:0;width:560px;height:1130px;{ph('entrance','58% center')}"></div>
{eye('Tour day')}
<div class="bod" style="position:absolute;left:76px;top:180px;width:440px;font-size:100px;line-height:1.02;color:{INK}">The tour starts <span class="it red">before hello.</span></div>
<div style="position:absolute;left:80px;top:790px;width:380px;font-size:32px;line-height:1.3;color:{INK}"><div style="border-top:3px solid {INK};padding:18px 0">Where do I park?</div><div style="border-top:3px solid {INK};padding:18px 0">Which door is it?</div><div style="border-top:3px solid {INK};padding:18px 0">Does it look like the photos?</div></div>
{foot('sdm',False)}''')

# Jan 10  reviews at night, clock
T['0110']=S(f'''{eye('Reviews',SOFT)}
<div class="ital" style="position:absolute;left:0;right:0;top:170px;text-align:center;font-family:Inst;font-size:400px;line-height:1;color:{PAP};letter-spacing:-.03em">11:48</div>
<div class="bod it" style="position:absolute;left:76px;top:610px;width:940px;font-size:86px;line-height:1.05;color:#F0523C">Somebody is reading your reviews in bed.</div>
<div style="position:absolute;left:80px;right:80px;top:850px;background:#1C1B1A;border-radius:24px;padding:34px 38px"><div style="display:flex;gap:16px;align-items:center"><span style="color:#F0523C;font-size:34px;letter-spacing:6px">&#9733;&#9733;&#9733;&#9733;&#9733;</span><span class="mono" style="font-size:20px;color:#8c867c">2 days ago / Example</span></div><div class="news" style="font-size:37px;line-height:1.3;color:{PAP};margin-top:14px">The heater quit on a Sunday. Someone was here in an hour.</div></div>
{foot('sdm',True)}''',bg=INK)

# Jan 11  Map Reach 7x7 grid
g=[[9,8,7,6,8,11,14],[7,5,4,4,6,9,12],[6,3,2,2,3,7,10],[5,2,1,1,2,5,8],[6,3,1,2,3,6,9],[8,5,3,4,5,8,13],[12,9,7,6,9,12,15]]
def col(v): return ('#D2321E',PAP) if v<=3 else (('#F2B8AE',INK) if v<=7 else ('#E8E4DC','#6B665E'))
T['0111']=S(f'''{eye('Inside LocalLift')}
<div class="bod" style="position:absolute;left:76px;top:140px;width:940px;font-size:98px;line-height:1.03;color:{INK}">Your map rank is not <span class="it red">one number.</span></div>
<div style="position:absolute;left:185px;top:395px;width:710px;display:grid;grid-template-columns:repeat(7,1fr);gap:16px">'''+''.join(f'<div style="aspect-ratio:1;border-radius:50%;background:{col(v)[0]};color:{col(v)[1]};display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:700">{v}</div>' for r in g for v in r)+f'''</div>
<div style="position:absolute;left:80px;top:1128px;width:920px;display:flex;justify-content:space-between;align-items:center;font-size:31px;color:{INK}"><span style="white-space:nowrap;font-size:28px">49 spots around one community. Same search, same day.</span><span class="ex">Example</span></div>
{foot('ll',False,bottom=60)}''')

# Jan 12  audited before it ships
ck=['Does every number match its source?','Is the date on it the real date?','Would it hold up in your meeting?']
T['0112']=S(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:560px;background:{INK}"></div>{eye('The SocialDM difference',SOFT)}
<div class="bod" style="position:absolute;left:76px;top:145px;width:940px;font-size:102px;line-height:1.03;color:{PAP}">Every report gets audited <span class="it" style="color:#F0523C;white-space:nowrap">before it ships.</span></div>
<div style="position:absolute;left:80px;right:80px;top:620px">'''+''.join(f'<div style="display:flex;align-items:center;gap:32px;height:136px;border-bottom:2px solid #DAD6CE"><svg width="58" height="58" viewBox="0 0 58 58"><rect x="3" y="3" width="52" height="52" fill="none" stroke="{INK}" stroke-width="4"/><path d="M12 30 L25 43 L52 6" fill="none" stroke="{RED}" stroke-width="8"/></svg><span class="news" style="font-size:44px;color:{INK}">{t}</span></div>' for t in ck)+f'''</div>
{foot('sdm',False)}''')

# Jan 13  not the only map
pins=[('Google Maps',190,560,RED,PAP),('Apple Maps',560,700,INK,PAP),('Bing Maps',300,890,PAP,INK)]
T['0113']=S(f'''<svg style="position:absolute;left:0;top:430px" width="1080" height="700" viewBox="0 0 1080 700"><rect width="1080" height="700" fill="#EFECE6"/><g stroke="#fff" fill="none"><path d="M-20 190 L1100 90" stroke-width="34"/><path d="M-20 470 L1100 560" stroke-width="34"/><path d="M230 -20 L330 720" stroke-width="26"/><path d="M700 -20 L640 720" stroke-width="44"/><path d="M900 -20 L960 720" stroke-width="18"/><path d="M-20 330 L1100 330" stroke-width="16"/><path d="M480 -20 L470 720" stroke-width="14"/></g><path d="M-20 640 C 250 560 420 760 700 650 S 1000 560 1100 620 L1100 720 L-20 720Z" fill="#DDE6EA"/><rect x="730" y="140" width="150" height="150" fill="#DCE5D6"/></svg>
{eye('Listings')}
<div class="bod" style="position:absolute;left:76px;top:145px;width:940px;font-size:106px;line-height:1.02;color:{INK}">Google is not <span class="it red">the only map.</span></div>'''+''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;background:{b};color:{c};padding:22px 34px;border-radius:60px;font-size:40px;font-weight:700;box-shadow:0 16px 36px rgba(0,0,0,.18)">{n}<span style="position:absolute;left:52px;bottom:-22px;border:14px solid transparent;border-top-color:{b};border-bottom:0;border-top-width:24px"></span></div>' for n,x,y,b,c in pins)+f'''{foot('sdm',False)}''')

# Jan 14  7,041
T['0114']=S(f'''<div class="photo" style="left:0;top:0;width:1080px;height:1350px;{ph('path','70% center')}"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,14,.35),rgba(14,14,14,.15) 30%,rgba(14,14,14,.9) 62%,rgba(14,14,14,.97))"></div>
{eye('The Numbers / Montage, Tigard',PAP)}
<div class="fra" style="position:absolute;left:66px;top:560px;font-size:330px;font-weight:600;line-height:1;letter-spacing:-.03em;color:{PAP}">7,041</div>
<div class="bod it" style="position:absolute;left:80px;top:900px;width:930px;font-size:52px;line-height:1.12;color:{PAP}">website clicks, direction requests and calls from one Google listing.</div>
<div class="mono" style="position:absolute;left:80px;top:1062px;font-size:23px;color:{SOFT}">March 1 to October 18, 2026</div>
{foot('sdm',True)}''',bg=INK)

# Jan 15  two weeks in, swiss red/paper grid
cells=''
for d in range(1,16):
    on=d in (4,6,8)
    cells+=f'<div style="height:118px;background:{RED if on else "#fff"};border:2px solid {RED if on else "#DAD6CE"};color:{PAP if on else INK};padding:12px 16px"><span class="fra" style="font-size:44px;font-weight:600">{d}</span></div>'
T['0115']=S(f'''{eye('January 15')}
<div class="bod" style="position:absolute;left:70px;top:135px;width:950px;white-space:nowrap;font-size:134px;line-height:1.0;color:{INK}">Two weeks in.<br><span class="it red" style="font-size:134px">Still posting?</span></div>
<div style="position:absolute;left:80px;right:80px;top:500px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px">{cells}</div>
<div class="news" style="position:absolute;left:80px;top:925px;width:900px;font-size:40px;line-height:1.3;color:{INK}">The first week is easy. A feed earns trust in week three, when nobody feels like it.</div>
{ex(1075)}{foot('sdm',False)}''')
