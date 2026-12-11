"""Append the reviewed additional vocabulary without changing existing card IDs."""
import json,re
from pathlib import Path
from applysyn import conv
root=Path(__file__).resolve().parents[1]
def read(p):return json.loads((root/p).read_text())
def write(p,v):(root/p).write_text(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n')
def norm(s):return re.sub(r'\s+',' ',re.sub('[\ue000-\ue006]','',s).lower()).strip().rstrip('.,;:!?').strip()
def mk(s):
    for a,b in [('A','\ue001'),('D','\ue002'),('G','\ue003')]:
        s=re.sub(r'\['+a+r':(.*?)\]',lambda m:b+m[1]+'\ue000',s)
    return re.sub(r'\*\*(.*?)\*\*',lambda m:'\ue005'+m[1]+'\ue006',s)
data=read('data/modelltests.json');zer=read('data/zer.json')
langs=['en','uk','el','fr','fa'];tr={l:read('data/tr/'+l+'.json') for l in langs}
added=0
for row in (root/'tools/mt-extra-45.txt').read_text().splitlines():
    n,p,front,lv,d,ex,ext,parts,fam,syn,*translations=row.split('|')
    assert len(translations)==5
    test=next(t for t in data['tests'] if t['id']=='m'+n)
    part=next(x for s in test['sections'] for x in s['parts'] if x['id']==p)
    if any(norm(w['front'])==norm(front) for w in part['words']):continue
    existing={w['id'] for w in part['words']}
    i=1
    while f'mt{n}-{p}-{i}' in existing:i+=1
    z={'p':parts,'s':d,'ex':ex,'fam':' · '.join(fam.split(';'))}
    conv(z,[] if syn=='—' else syn.split(';'),[])
    forms=['genehmigen','genehmigte','hat genehmigt'] if front.startswith('genehmigen') else None
    w={'id':f'mt{n}-{p}-{i}','front':mk(front),'def':mk(d),'ex':mk(ex),'forms':forms,'lv':lv,'ext':mk(ext),'zer':z}
    part['words'].append(w);added+=1
    k=norm(front);zer.setdefault(k,z)
    for l,v in zip(langs,translations):tr[l].setdefault(k,v)
write('data/modelltests.json',data);write('data/zer.json',zer)
for l,v in tr.items():write('data/tr/'+l+'.json',v)
print('Added:',added)
