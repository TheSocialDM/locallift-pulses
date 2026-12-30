"""Build one Pillar community's LocalLift Live app from tools/pillar_props.py and its Market Survey.
Makes: live/<folder>/ (icons, wordmark, hero, shots, data.json, access.json, manifests, v3, demo), team/<key>/leasing + card,
live/apps.json, live/leasing-homes.json, netlify-live/_redirects and the review page in the moveinlocal repo when its path is given.
Usage: python3 tools/new_pillar_app.py <key> <APPV> [moveinlocal path]
Codes are never written to the repo: the team code and personal code come from env LL_TEAM and LL_MICHAEL, only their hashes are saved."""
import sys,os,re,json,hashlib,math,subprocess,shutil,copy
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pillar_props
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
K,APPV=sys.argv[1],sys.argv[2];MIL=sys.argv[3] if len(sys.argv)>3 else None
P=pillar_props.PROPS[K];F=os.path.join(R,'live',P['folder']);os.makedirs(F+'/shots',exist_ok=True);os.makedirs(F+'/v3',exist_ok=True)
FD=os.environ.get('LL_FONTS','/home/user/t/node_modules/@fontsource')
def font(sz,w=600,fam='montserrat'): return ImageFont.truetype(f'{FD}/{fam}/files/{fam}-latin-{w}-normal.woff2',sz)
rgb=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5))
# ---------- wordmark, icons, photos
def spaced(d,x,y,t,f,fill,sp,anchor='lm'):
    for ch in t: d.text((x,y),ch,font=f,fill=fill,anchor=anchor);x+=d.textlength(ch,font=f)+sp
    return x-sp
def width(d,t,f,sp): return sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1)
def star(d,cx,cy,r,cols,s=1):
    for i in range(12):
        a=math.pi*2*i/12-math.pi/2;rr=r*(1 if i%3==0 else .72 if i%3==1 else .6);b=math.pi/12
        d.polygon([(cx,cy),(cx+math.cos(a-b)*rr*.34,cy+math.sin(a-b)*rr*.34),(cx+math.cos(a)*rr,cy+math.sin(a)*rr),(cx+math.cos(a+b)*rr*.34,cy+math.sin(a+b)*rr*.34)],fill=cols[i%len(cols)])
def wordmark(c,path):
    im=Image.new('RGBA',(1440,280),(0,0,0,0));d=ImageDraw.Draw(im);a,b=P['word']
    if K=='56-north':
        f=font(200,700);g=font(200,500);w=d.textlength('56',font=f)+width(d,'North',g,2)+230;x=(1440-w)/2
        d.text((x,150),'56',font=f,fill=c,anchor='lm');x+=d.textlength('56',font=f)+6;x=spaced(d,x,150,'North',g,c,2);star(d,x+130,140,105,[c])
    elif K=='circa':
        f=font(200,500);w=width(d,a,f,70);spaced(d,(1440-w)/2,100,a,f,c,70);g=font(62,600);w=width(d,b,g,34);spaced(d,(1440-w)/2,236,b,g,c,34)
    elif K=='2nd-and-john':
        f=font(270,400,'abril-fatface');d.text((720,140),a,font=f,fill=c,anchor='mm')
    else:
        f=font(156 if len(a)<8 else 88,600);sp=f.size*.18;w=width(d,a,f,sp);spaced(d,(1440-w)/2,140,a,f,c,sp)
    im.resize((720,140),Image.LANCZOS).save(path)
wordmark((255,255,255,255),F+'/logo-white.png');wordmark(rgb(P['col'][3])+(255,),F+'/logo-umber.png')
def icon():
    S=1024;im=Image.new('RGB',(S,S),rgb(P['col'][0]));d=ImageDraw.Draw(im);W=(255,255,255)
    if K=='56-north':
        star(d,S/2,S*.33,S*.2,[(242,160,61),(255,255,255),(143,208,222)]);d.text((S/2,S*.70),'56',font=font(430,700),fill=W,anchor='mm')
    elif K=='circa':
        m=rgb(P['col'][4]);d.ellipse([90,90,S-90,S-90],outline=m,width=16);f=font(210,500);w=width(d,'CIRCA',f,22);f=font(int(210*690/w),500);sp=22*690/w;w=width(d,'CIRCA',f,sp);spaced(d,(S-w)/2,S/2,'CIRCA',f,m,sp)
    elif K=='2nd-and-john':
        d.text((S/2,S*.49),'2+J',font=font(470,400,'abril-fatface'),fill=W,anchor='mm')
    else:
        d.text((S/2,S*.47),P['word'][0][0],font=font(594,600),fill=W,anchor='mm');d.rectangle([S*.34,S*.8,S*.66,S*.82],fill=W)
    return im
ic=icon()
for s in (180,192,512): ic.resize((s,s),Image.LANCZOS).save(F+f'/icon-{s}.png')
def save(src,dst,mw,q):
    im=Image.open(os.path.join(R,src)).convert('RGB');im.thumbnail((mw,mw));im.save(dst,quality=q)
_h=Image.open(os.path.join(R,P['hero'])).convert('RGB')
if P.get('hero_top'): _h=_h.crop((0,int(_h.height*P['hero_top']),_h.width,_h.height))   # trims a watermark at the top
_h.thumbnail((1400,1400));_h.save(F+'/hero.jpg',quality=85)
for s in P['shots']: save(s[1],F+f'/shots/{s[0]}.jpg',1000,82)
shutil.copy(R+'/live/huxley-h7k2/qr.js',F+'/qr.js')
# ---------- market survey
sv=open(f'{R}/market-survey/{P["survey"]}/index.html').read();dec=json.JSONDecoder()
def const(n): m=re.search(r'const '+n+r'\s*=\s*',sv);return dec.raw_decode(sv,m.end())[0]
def constjs(n):
    m=re.search(r'const '+n+r'\s*=\s*(\{.*?\});?\s*\n',sv);return json.loads(m.group(1))
OV={r[0]:r for r in const('OV')};WKS=const('WK');GOO=constjs('GOO');FE=constjs('FE');BB=const('BB');URL=constjs('URL');SPS=dict((a[0],a[1]) for a in const('SP'))
ME='__ME__';usd=lambda v:f'${int(round(v)):,}'
SV=('Dec 27','2026-12-27','12/27');RD=P['read']
avg=lambda n,b:next((r[2] for r in BB.get(b,[]) if r[0]==n),None)
pace=lambda n:round(sum(WKS[n])/len(WKS[n]),1)
move=lambda n:FE[n][0]+FE[n][1]
goo=lambda n:(f'{GOO[n][0]:.1f} ({GOO[n][1]})' if GOO.get(n) and GOO[n][0] else 'Not in data')
BED={'0':'Studio average','1':'1 bed average','2':'2 bed average'};BSH={'0':'studio avg','1':'1 bed avg','2':'2 bed avg'}
beds=(['0'] if P.get('studio') else [])+P['beds']
others=[n for n in OV if n!=ME];ravg=round(sum(pace(n) for n in others)/len(others),1);rl=round(sum(OV[n][2] for n in others)/len(others),1);ml=OV[ME][2]
n0=P['name'];SITE=P['site'];sp=P['sp']
low=lambda a,b:'even' if a==b else ('us' if b<a else 'them')
ourMove=f'Our regular application plus admin fees come to {usd(move(ME))}'+(f' ({usd(FE[ME][0])} plus {usd(FE[ME][1])}).' if FE[ME][1] else ', with no admin fee listed.')+' A deposit is extra.'
B=f'Rents, fees and review site ratings: market data {SV[0]}, average asking rent. {n0} offer and prices from its website {RD[0]}. {ourMove}'
if K=='circa': B+=' Today’s website offer lowers admin to $99 and waives the application fee on 12 to 13 month leases.'
items=[]
for n in P['rivals']:
    o=P['rv_over'].get(n) or dict(special='No offer shown on their website',short='No offer shown',win='us',checked='Dec 30')
    v=[['Special',o['short'],P['spS'],o['win']]]
    v+=[[BED[b],usd(avg(n,b)),usd(avg(ME,b)),low(avg(n,b),avg(ME,b))] for b in beds if avg(n,b) and avg(ME,b)]
    v.append(['Application plus admin',usd(move(n)),usd(move(ME)),low(move(n),move(ME))])
    a,b=GOO.get(n,[None])[0],GOO[ME][0];v.append(['Review site rating',goo(n),goo(ME),'ask' if not a else 'even' if a==b else 'us' if b>a else 'them'])
    v.append(['Leases a week',f'{pace(n):.1f}',f'{pace(ME):.1f}','even' if pace(n)==pace(ME) else 'us' if pace(ME)>pace(n) else 'them'])
    ciso={'Dec 30':'2026-12-30','Dec 26':'2026-12-26'}[o['checked']]
    items.append({"name":n,"where":('Steps away' if OV[n][1]<.05 else f'{OV[n][1]:.1f} miles away'),"special":o['special'],"from":[[usd(avg(n,b)),BSH[b]] for b in beds if avg(n,b)],
      "fees":f'Application plus admin fees come to {usd(move(n))} in market data. Ask about their deposit.',"tip":P['tips'][n],"vs":v,"basis":f'Special read on their website {o["checked"]}. '+B,"url":URL[n],"feesChecked":SV[0],"checked":o['checked'],"checkedIso":ciso})
OLD=min(((i['checked'],i['checkedIso']) for i in items),key=lambda x:x[1])
us={"special":P['offer'],"from":[[a,c] for a,b,c in P['prices']],"pets":P['pets'],"showoff":P['showoff'],"specialShort":sp,"ends":P['ends'],
  "basis":f"Rival rents are averages in the market data ({SV[0]}), compared with {n0}'s average. Lease terms differ by community, so confirm the term before quoting a difference.","avg":[[usd(avg(ME,b)),BSH[b]] for b in beds if avg(ME,b)]}
G=P['google'];GL=f"https://www.google.com/maps/place/?q=place_id:{P['place']}";gb=P['gbp']
fast=sorted(others,key=pace,reverse=True)[:4]
spl='; '.join(f"{i['name']}: {i['special'][0].lower()+i['special'][1:]}" for i in items)
feed=[{"src":f"{n0} website","date":RD[0],"tone":"info","title":f"Our offer: {sp}","body":f"{SITE} shows this today. "+' '.join(f"{b.replace(' from','').replace('1 bed plus den','1 bedroom plus den').replace('1 bed','1 bedroom') if 'Studio' not in b else 'Studio'} homes from {a}." for a,b,c in P['prices']).replace('1 bed ','1 bedroom ').replace('2 bed homes','2 bedroom homes').replace('1 bedroomroom','1 bedroom'),"action":"Ask the move in date and lease term first, then confirm which homes qualify with your manager."},
  {"src":"Google reviews","date":G['date'],"tone":G['feed'][0],"title":G['feed'][1],"body":G['feed'][2],"link":GL,"linkLabel":f"Open {n0} reviews on Google"},
  {"src":"Rival watch","date":OLD[0],"tone":"warn","title":"What the three closest rivals offer","body":spl[0].upper()+spl[1:]+'.',"action":"Ask what total monthly price and lease term they were quoted, then compare on the same terms."},
  {"src":"Market Survey","date":SV[0],"tone":"good" if ml>=rl else "warn","title":f"{ml:.1f}% leased, rivals average {rl:.1f}%","body":f"{n0} signed {pace(ME):.1f} leases a week from Nov 22 to Dec 26. Rivals averaged {ravg:.1f}."}]
if G['feed'][3]: feed[1]['action']=G['feed'][3]
if gb: feed.append({"src":"Google listing","date":gb['span'].split(' to ')[1],"tone":"info","title":f"{gb['clicks']} website clicks from Google","body":f"From {gb['span']} the Google listing drove {gb['clicks']} website clicks, {gb['dirs']} direction requests and {gb['calls']} call taps."})
tiles=[[G['rating'],"Google rating",f"{G['count']} reviews, read {G['date']}"],[f"{ml:.1f}%","Leased",f"Rivals {rl:.1f}%, Market Survey {SV[0]}"],[usd(move(ME)),"Application plus admin",("Before today’s offer. " if K=='circa' else '')+f"Deposit is extra, read {RD[0]}"],
  [str(gb['clicks']),"Website clicks from Google",gb['span']] if gb else [f"{pace(ME):.1f}","Leases a week",f"Rivals {ravg:.1f}, Nov 22 to Dec 26"]]
rows=sorted([[n,f'{GOO[n][0]:.1f}',GOO[n][1],0,0] for n in P['rivals'] if GOO.get(n) and GOO[n][0]]+[[f'{n0} (you)',f'{GOO[ME][0]:.1f}',GOO[ME][1],0,0]],key=lambda r:-float(r[1]))
# the app's table is drawn for exactly three columns
T3=[b for b in ('1','2') if avg(ME,b) and any(avg(n,b) for n in P['rivals'])]
rvh=(["Community"]+[BED[b] for b in T3]+["Leases a week"])[:3]
rv=[([n0 if n==ME else n]+[usd(avg(n,b)) if avg(n,b) else 'Not listed' for b in T3]+[f"{pace(n):.1f}"])[:3] for n in [ME]+P['rivals']]
sh=lambda n:{'IMT Desert Ridge':'IMT','Portrait at Hance Park':'Portrait','Arts District Apartments':'Arts District','Metro on First':'Metro','Windsor Queen Anne':'Windsor','AVA Queen Anne':'AVA'}.get(n,n)
r1,r2=P['rivals'][:2]
cards=[{"lab":"WHERE WE STAND OUT","p":["new","New"],"h":"Use these on every tour","b":P['standout'][0].upper()+P['standout'][1:]+'.',"src":f"{n0} website {RD[2]} · market data {SV[2]}",
   "cmp":{"cols":[P['short'],sh(r1),sh(r2)],"rows":[["Review sites"]+[(f'{GOO[n][0]:.1f}' if GOO[n][0] else 'None') for n in (ME,r1,r2)],["Application plus admin"]+[usd(move(n)) for n in (ME,r1,r2)],["1 bed average"]+[usd(avg(n,'1')) for n in (ME,r1,r2)]]},"chips":P['chips']},
  {"lab":"SPECIALS WATCH","c":"warn","p":["m","Measured"],"h":f"Our offer: {sp}","b":"Compare the total someone would pay on the same lease term, not only the weeks free.","src":f"{n0} website {RD[2]} · rival websites 12/26 to {RD[2]}","list":[[n0,P['offer'].split(' Ask your manager')[0],"me"]]+[[i['name'],i['special'],""] for i in items]},
  {"lab":"WHO IS TAKING THE RENTERS","p":["m","Measured"],"h":f"We count {pace(ME):.1f} leases a week, rivals average {ravg:.1f}","t":"rivals","src":"Market Survey · leases 11/22 to 12/26 · rents market data 12/27","more":f"Signing the most: "+', '.join(f"{n} ({pace(n):.1f} a week)" for n in fast)+f". {n0} is {ml:.1f}% leased against a {rl:.1f}% rival average."+(' With 80 homes, a lower lease count is expected.' if K=='2nd-and-john' else '')},
  {"lab":"GOOGLE REVIEWS","p":["m","Measured"],"h":f"{G['rating']} stars on {G['count']} reviews","b":G['praise'],"src":f"Google {G['date']}","stats":[[G['rating'],"Our Google rating"],[G['count'],"Our Google reviews"],list(G['stat'])],"note":"Every review we ask for grows our Google count. Ask at every move in, renewal and closed work order."}]
if gb: cards.append({"lab":"GOOGLE LISTING LEADS","p":["m","Measured"],"h":f"{gb['clicks']} website clicks, {gb['dirs']} direction requests, {gb['calls']} call taps","b":f"Renters saw your Google listing {gb['views']} times from {gb['vspan']}.","src":f"Google listing · {gb['span']}","stats":[[str(gb['clicks']),"Website clicks"],[str(gb['dirs']),"Directions"],[str(gb['calls']),"Call taps"]]})
bt={'0':'studio','1':'1 bedroom','2':'2 bedroom'}
pr=' and '.join(f"{bt[b]} {usd(avg(ME,b))}" for b in beds if avg(ME,b)) if len(beds)<3 else ', '.join(f"{bt[b]} {usd(avg(ME,b))}" for b in beds)
why=''.join(f"<li>{i['name']}: {i['special'][0].lower()+i['special'][1:]}.</li>" for i in items if 'No offer' not in i['special'])
ex=[{"k":"edge","q":"Where do we stand out against rivals?","a":f"From the {n0} website: {P['standout']}.","s":f"{n0} website {RD[2]}"},
 {"k":"ops","q":"Who showed the tour? Pending service requests?","a":"Tour agents and service requests live in your property management system, which is not connected to this app. Tours you log in Tour mode are on your desk list.","s":"LocalLift Live"},
 {"k":"why","q":"Why are tours not signing?","a":f"We cannot see each person’s reason, but here is what they see when they compare you:<ul>{why}</ul>What wins them back: {P['lead']}, plus {sp}.","s":f"Rival websites 12/26 to {RD[2]}"},
 {"k":"specials","q":"What specials are rivals running?","a":spl[0].upper()+spl[1:]+f". Ours: {sp}.","s":f"Rival websites 12/26 to {RD[2]} · {n0} website {RD[2]}"},
 {"k":"rivals","q":"Who is taking our renters?","a":"The rivals signing the most: "+', '.join(f"{n} ({pace(n):.1f} a week)" for n in fast)+f". {n0} signed {pace(ME):.1f} a week and is {ml:.1f}% leased.","s":"Market Survey · leases 11/22 to 12/26"},
 {"k":"price","q":"Are we priced right?","a":f"Our average asking rents: {pr}. {P['price_note']}".strip(),"s":f"Market Survey {SV[2]}"},
 {"k":"reviews","q":"How are our reviews?","a":f"{G['rating']} stars from {G['count']} Google reviews. {G['praise']}","s":f"Google · read {G['date']}"},
 {"k":"ai","q":"Is AI sending renters our way?","a":f"AI answer tracking for {n0} is not in the app yet.","s":"LocalLift Live"}]
fu=[dict(f,link=GL if f.get('link')=='GL' else f.get('link')) for f in P.get('followups',[])]
team=os.environ['LL_TEAM'];mc=os.environ['LL_MICHAEL'];H=lambda s:hashlib.sha256(s.encode()).hexdigest()
D={"property":P['full'],"city":P['citylong'],"updated":os.environ.get('LL_NOW','2026-12-30T12:00:00-07:00'),"updatedLabel":os.environ.get('LL_NOWL','Dec 30, 12:00 pm Phoenix time'),
 "rv":{"rating":G['rating'],"count":G['count'],"vs":"Rival scores come from review sites, not Google. Every ask grows our Google count."},"feed":feed,"tiles":tiles,
 "rivals":{"date":SV[0]+" market data","rows":rows,"note":f"All ratings here are review site averages from the {SV[0]} market data, not Google. Our Google rating is {G['rating']} ({G['count']})."},
 "ask":{"title":"This week: ask for one review","moments":["At every move in","At every renewal","When a work order is closed"],"points":[f"We are at {G['rating']} stars on {G['count']} reviews.","Ask in person, then send the link the same day.","One a week is the target."]},
 "teamCodeHash":H(P['salt']+':'+team),"reviewLink":"https://search.google.com/local/writereview?placeid="+P['place'],"trackBase":f"https://moveinlocal.com/review/{K}/","shortLink":f"moveinlocal.com/review/{K}","asks":{"sent":0,"opened":0,"through":"Dec 29"},
 "talk":{"checked":RD[0],"checkedIso":RD[1],"offer":P['offer'],"prices":[[a,b] for a,b,c in P['prices']],"more":[]},"followups":fu,"occupancy":None,"snapIdeas":{"month":"January","items":P['snap']},
 "compete":{"checked":OLD[0],"checkedIso":OLD[1],"items":items,"us":us,"changes":[]},
 "market":{"rvh":rvh,"rv":rv,"srh":["Source","Visits","Leads"],"sr":[],"pts":[f"Our offer: {sp}. Confirm which homes qualify with your manager.",ourMove+(' Today’s offer lowers admin to $99 and waives the application fee.' if K=='circa' else ''),f"Lead with {P['lead']}."],"cards":cards,"ex":ex,"line":"Nearby offers: "+'; '.join(f"{i['name']} ({i['special'][0].lower()+i['special'][1:]})" for i in items)+".","briefSrc":f"Market data {SV[2]} · {n0} website {RD[2]} · Google {G['date']}","checked":RD[0],"checkedIso":RD[1]},
 "uploadUrl":P['upload'],"dbxFolder":P['dbx'],"reminders":[P['reminder']] if P.get('reminder') else [],
 "shots":[dict({"img":s[0],"title":s[2],"tag":s[3],"tip":s[4]},**({"wide":True} if len(s)>5 else {})) for s in P['shots']],"team":{"month":"December","updated":RD[0],"rows":[],"total":0,"shoutouts":[]}}
json.dump(D,open(F+'/data.json','w'),ensure_ascii=False,indent=1)
json.dump({"about":f"LocalLift Live {K} access. staff = active personal code hashes. Remove a hash to lock that phone. staffOnly true retires the shared team link. notes = one time messages, to all or to listed hashes.","staffOnly":True,"staff":[H(P['salt']+':p:'+mc)],"notes":[]},open(F+'/access.json','w'),indent=1)
he=P['full'].replace('&','&amp;')
open(F+'/index.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta http-equiv="refresh" content="0;url=v3/"><title>LocalLift Live · {he}</title></head><body><a href="v3/">Open LocalLift Live</a></body></html>\n')
v=P['v'];mf=lambda s,bg,pre:{"name":f"LocalLift Live · {P['full']}","short_name":f"{P['short']} Live","start_url":s,"scope":"./","display":"standalone","background_color":bg,"theme_color":"#1c1c1e","icons":[{"src":f"{pre}icon-192.png?v={v}","sizes":"192x192","type":"image/png"},{"src":f"{pre}icon-512.png?v={v}","sizes":"512x512","type":"image/png"}]}
json.dump(mf('./v3/','#f6f5f3',''),open(F+'/manifest.json','w'),ensure_ascii=False);json.dump(mf('./','#000000','../'),open(F+'/v3/manifest.json','w'),ensure_ascii=False)
run=lambda *a:subprocess.run([sys.executable]+list(a),cwd=R,check=True)
run('tools/pillar_print.py',K);run('tools/build_pillar_app.py',K,APPV);run('tools/build_pillar_leasing.py',K)
# ---------- shared lists
p=R+'/live/leasing-homes.json';J=json.load(open(p));J['pages'][K]={"site":f"https://www.{SITE}/floorplans","checked":RD[1],"plans":P['homes'],"asof":f"Starting rents from {SITE} on {RD[0]}, 2026, and they change often."}
json.dump(J,open(p,'w'),ensure_ascii=False,indent=1);run('tools/refresh_leasing_homes.py')
p=R+'/live/apps.json';J=json.load(open(p));J['apps']=[a for a in J['apps'] if a['folder']!='live/'+P['folder']]+[{"property":P['full'],"folder":"live/"+P['folder'],"pulse":None,"placeId":P['place'],"moveinlocalPath":None,"ga4":"563717917","added":RD[1],"site":f"https://www.{SITE}/floorplans","rivals":[URL[n] for n in P['rivals']],"teamCodePrefix":P['salt']+':',"reviewPage":"moveinlocal.com/review/"+K,"portfolio":"Pillar Communities","guide":"Ava","marketSurvey":f"market-survey/{P['survey']}/","builder":f"tools/pillar_props.py + tools/new_pillar_app.py {K} (first build only, the daily refresh edits live files)"}]
json.dump(J,open(p,'w'),ensure_ascii=False)
p=R+'/netlify-live/_redirects';t=open(p).read()
if f'/{K} ' not in t:
    t=t.replace('/michael/multifamily',f"/{K}  /{P['folder']}/v3/  301\n/meet/{K}/:name  https://thesocialdm.github.io/locallift-pulses/team/{K}/leasing/?by=:name&src=link  302\n/michael/multifamily",1);open(p,'w').write(t)
if MIL:
    s=open(MIL+'/review/cuvee/index.html').read();s=s.replace("property:'cuvee'",f"property:'{K}'").replace('ChIJWW93lKNBK4cRWrru46ZzwgU',P['place']).replace('live/cuvee-c6v2/hero.jpg',f"live/{P['folder']}/hero.jpg").replace('#7b2340',P['col'][0]).replace('Cuvee',he)
    assert 'uvee' not in s;os.makedirs(f'{MIL}/review/{K}',exist_ok=True);open(f'{MIL}/review/{K}/index.html','w').write(s)
print('done',K,'invite',D['teamCodeHash'][:16])
