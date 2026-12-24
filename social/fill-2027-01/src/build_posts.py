import re,json,datetime,collections
from xmas import XMAS,REVIEW
R='https://raw.githubusercontent.com/TheSocialDM/locallift-pulses/'
B=R+'claude/project-thread-cgar5o/social/fill-2027-01/png/'
ALT=json.load(open('alt.json'))
A={('sdm','ig'):(5426568,'The SocialDM','Instagram','11:15'),('sdm','fb'):(5426568,'The SocialDM','Facebook','11:15'),('sdm','li'):(5426568,'Michael Shad (personal)','LinkedIn','07:45'),('sdm','co'):(8337527,'The SocialDM company page','LinkedIn','08:15'),
('sig','ig'):(7748638,'LocalLift Signature','Instagram','10:15'),('sig','fb'):(7748638,'LocalLift Signature','Facebook','10:15'),('sig','li'):(7748638,'LocalLift Signature','LinkedIn','10:15')}
LI_IMG={'2027-01-01','2027-01-05','2027-01-06','2027-01-13','2027-01-14'}
posts=[];err=[]
for br,f in (('sdm','captions_sdm.md'),('sig','captions_sig.md')):
    for ch in re.split(r'(?m)^## ',open(f).read())[1:]:
        h,t=ch.split('\n',1); m=re.match(r'(\S+) (\w+)(?: \| (.*))?$',h); d,n,fc=m[1],m[2],m[3] or ''
        t=t.strip(); t={'XMAS':XMAS,'REVIEW':REVIEW}.get(t,t)
        bid,acc,net,tm=A[br,n]; img=alt=None
        if br=='sig':
            img=R+f'main/social/signature-vr/signature-vr-{d}.png' if d<'2027-01-03' else B+f'signature-{d}.png'; alt=ALT['sig'][d]
        elif n in('ig','fb') or d in LI_IMG: img=B+f'socialdm-{d}.png'; alt=ALT['sdm'][d]
        elif d=='2026-12-25': img='https://static.metricool.com/planner/202612/5426568-file-12793542200098315055.jpeg'; alt='A holiday dinner table with lit white candles, pine branches, glasses and folded napkins on plates, in warm candlelight.'
        p=dict(id=f'{br}-{n}-{d}',brandId=bid,account=acc,network=net,date=d,time=tm,text=t,firstComment=fc,image=img,alt=alt); posts.append(p)
        full=t+' '+fc+' '+(alt or '')
        def e(x): err.append(p['id']+': '+x)
        if re.search('[—–‑−]',full) or re.search(r'\s-\s|--',full): e('dash')
        w=re.findall(r'\b[A-Za-z]+-[A-Za-z]+\b',t+(alt or ''))
        if w: e('hyphen '+str(w))
        if 'utm' in full: e('utm')
        if 'http' in t or '.com' in t: e('url in text')
        k=len(re.findall(r'#\w+',t)); want=3 if n in('li','co') else 5
        if k!=want: e(f'hashtags {k}')
        if re.search('[\U0001F000-\U0001FFFF\u2600-\u27BF]',full): e('emoji')
        if '\n\n\n' in t: e('blank')
        if br=='sdm' and n!='ig' and not fc and d not in ('2026-12-31','2027-01-01'): e('no first comment')
        for b in ('human review','guarantee',"isn't just",'to be fair','unlock','game changer','elevate'):
            if b in full.lower(): e(b)
        if n=='ig' and len(t)>1000: e('long ig')
posts.sort(key=lambda p:(p['date'],p['time'],p['id']))
c=collections.Counter(p['text'].split('\n')[0] for p in posts)
err+=[f'dup hook {k}' for k,v in c.items() if v>1]
json.dump(posts,open('posts.json','w'),indent=1,ensure_ascii=False)
print(len(posts),collections.Counter((p['account'],p['network']) for p in posts)); print('\n'.join(err) or 'checks clean')
