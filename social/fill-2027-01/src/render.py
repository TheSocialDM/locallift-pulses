import json,sys,pathlib,subprocess,importlib
import base
H=pathlib.Path(__file__).parent
out=[]
for mod,pre in (('gen_sdm','socialdm'),('gen_sig','signature')):
    if not (H/f'{mod}.py').exists(): continue
    base.T.clear(); sys.modules.pop(mod,None); m=importlib.import_module(mod)
    for k,h in base.T.items():
        y='2026-12-31' if k=='1231' else f'2027-{k[:2]}-{k[2:]}'
        f=base.HTML/f'{pre}-{y}.html'; f.write_text(h); out.append([f.as_uri(),str(H.parent/'png'/f'{pre}-{y}.png')])
only=sys.argv[1:]
out=[o for o in out if not only or any(a in o[1] for a in only)]
pathlib.Path('/home/user/work/jobs.json').write_text(json.dumps(out))
subprocess.run(['node','/home/user/work/shot.cjs'],check=True)
