import json,re
P='data/words.json'; d=json.load(open(P))
TL=re.compile(r'\s*\ue005([A-Za-zäöüÄÖÜ]+:)\ue006\s*$')
def fix_list(exs, whole_ids):
  out=list(exs); i=0
  while i < len(out):
    e=out[i]; m=TL.search(e)
    if m:
      if i+1 < len(out):
        if e.strip().startswith('\ue005') and e.strip().endswith(':\ue006') and e.count('.')==0:   # ganze Zeile ist Überschrift
          out[i+1]=e.strip()+' '+out[i+1]; out.pop(i); continue
        out[i]=e[:m.start()].rstrip(); out[i+1]='\ue005'+m.group(1)+'\ue006 '+out[i+1]
      else:
        out[i]=e[:m.start()].rstrip()
    i+=1
  return out
n=0
for l in d:
  for c in l['cards']:
    if c.get('notes'):
      idx=[k for k,x in enumerate(c['notes']) if x[0]=='ex']; exs=[c['notes'][k][1] for k in idx]; new=fix_list(exs,None)
      if new!=exs:
        n+=1; rest=[x for x in c['notes'] if x[0]!='ex']
        # keep positions: rebuild with ex notes in original slots order
        it=iter(new); notes=[]
        for x in c['notes']:
          if x[0]=='ex':
            v=next(it,None)
            if v is not None: notes.append(['ex',v])
          else: notes.append(x)
        c['notes']=notes
    for mm in c.get('m') or []:
      mm[1]=fix_list(mm[1],None)
    if c.get('ex'):
      m=TL.search(c['ex'])
      if m: c['ex']=c['ex'][:m.start()].rstrip()
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
print('cards fixed',n)
