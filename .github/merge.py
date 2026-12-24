"""Add one chapter's finished clips to this repo and push. usage: merge.py <recorder out folder> <chapter.json> <repo folder>"""
import json,re,sys,shutil,subprocess,pathlib,time,random
src,data,R=pathlib.Path(sys.argv[1])/'audio/dsm',json.load(open(sys.argv[2])),pathlib.Path(sys.argv[3]); dst=R/'audio/dsm'; ch=data[0]['key'].split('/')[0]
a=json.loads((src/'manifest.json').read_text())
for t in data:
    for s in t['sections']:
        f=src/t['key']/f"{s['id']}-{s['hash']}.mp3"; assert a['tracks'][t['key']][s['id']][0]==s['hash'] and f.stat().st_size>5000,f
def g(*x,check=True): return subprocess.run(['git','-C',str(R),*x],check=check).returncode
for n in range(12):
    g('fetch','-q','origin','main'); g('reset','-q','--hard','origin/main')
    m=json.loads((dst/'manifest.json').read_text())
    for t in data:
        shutil.rmtree(dst/t['key'],ignore_errors=True); shutil.copytree(src/t['key'],dst/t['key']); m['tracks'][t['key']]={s['id']:a['tracks'][t['key']][s['id']] for s in t['sections']}
    m['tracks']=dict(sorted(m['tracks'].items())); c=sorted({int(re.search(r'\d+',k).group()) for k in m['tracks']})
    m['available']='Ready for all chapters.' if len(c)==26 else 'Ready for Chapter'+('s ' if len(c)>1 else ' ')+', '.join(map(str,c))+'; other chapters use the device voice.'
    (dst/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':')))
    g('add','-A'); g('commit','-qm','Isabella clips for DSM-5-TR: '+ch)
    if g('push','-q','origin','HEAD:main',check=False)==0: print('PUSHED',ch,flush=True); break
    time.sleep(random.uniform(3,20))
else: sys.exit('could not push '+ch)
