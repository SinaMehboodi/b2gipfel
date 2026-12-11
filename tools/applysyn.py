import json,re,glob
def base(x): return re.sub(r'\s*\(.*?\)','',re.sub(r'\*\*','',x)).strip().lower()
def conv(z, syn, ant):
    fam=z.get('fam','') or ''
    w=''
    m=re.search(r'Achtung[^:]*:\s*(.*)$',fam)
    if m: w=m.group(1).strip(); fam=fam[:m.start()]
    items=[x.strip() for x in re.split(r'\s·\s',fam) if x.strip()]
    auto=[x for x in items if '↔' in x or '(Gegenteil)' in x]
    items=[x for x in items if x not in auto]
    if not ant:
        ant=[x.replace(' (Gegenteil)','').strip() for x in auto]
    sb={base(x) for x in syn+ant}
    f=[x for x in items if base(x) not in sb]
    z['f']=f; z['syn']=syn; z['ant']=ant
    if w: z['w']=w
    elif 'w' in z: del z['w']
def load(files):
    D={}
    for fn in files:
        for ln in open(fn):
            ln=ln.rstrip('\n')
            if not ln.strip(): continue
            p=ln.split('|')
            while len(p)<3: p.append('')
            D[p[0]]=([x.strip() for x in p[1].split(';') if x.strip()],[x.strip() for x in p[2].split(';') if x.strip()])
    return D
if __name__=='__main__':
    Z=json.load(open('app/data/zer.json')); K=list(Z)
    D=load(sorted(glob.glob('syn/s0*.txt')))
    n=0
    for i,k in enumerate(K):
        s,a=D.get(str(i),([],[])); conv(Z[k],s,a); n+=bool(s or a)
    json.dump(Z,open('app/data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
    M=load(['syn/smt.txt'])
    T=json.load(open('app/data/modelltests.json')); m=0
    for t in T['tests']:
        for sct in t['sections']:
            for p in sct['parts']:
                for wd in p['words']:
                    if 'zer' in wd:
                        s,a=M.get(wd['id'].replace('mt1-',''),([],[])); conv(wd['zer'],s,a); m+=bool(s or a)
    json.dump(T,open('app/data/modelltests.json','w'),ensure_ascii=False,separators=(',',':'))
    print('zer entries',len(K),'with syn/ant',n,'| MT with syn/ant',m)
