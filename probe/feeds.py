import json, urllib.request, urllib.parse, re
out={}
def get(u, origin=True):
    h={'User-Agent':'Mozilla/5.0'}
    if origin: h['Origin']='https://sinamehboodi.github.io'
    r=urllib.request.urlopen(urllib.request.Request(u,headers=h),timeout=25)
    return r.status, {k.lower():v for k,v in r.headers.items()}, r.read()
def itunes(q):
    try:
        s,h,b=get('https://itunes.apple.com/search?media=podcast&country=de&limit=8&term='+urllib.parse.quote(q),False)
        return [(x.get('collectionName'),x.get('artistName'),x.get('feedUrl')) for x in json.loads(b)['results']]
    except Exception as e: return [('ERR',str(e),None)]
out['search_inforadio']=itunes('Inforadio Nachrichten')
out['search_br']=itunes('BR24 Thema des Tages')
try:
    s,h,b=get('https://itunes.apple.com/lookup?id=1080345231',False); out['br_lookup']=json.loads(b)['results'][0].get('feedUrl')
except Exception as e: out['br_lookup']='ERR '+str(e)
def probe(name,u):
    try:
        s,h,b=get(u); t=b.decode('utf8','ignore')
        items=re.findall(r'<item>(.*?)</item>',t,re.S)[:3]; ep=[]
        for it in items:
            g=lambda p: (lambda m: m.group(1).strip()[:120] if m else None)(re.search(p,it,re.S))
            ep.append([g(r'<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>'), g(r'<enclosure[^>]*url="([^"]+)"'), g(r'<itunes:duration>(.*?)<'), g(r'<pubDate>(.*?)<')])
        o={'url':u,'status':s,'acao':h.get('access-control-allow-origin'),'ctype':h.get('content-type'),'items':ep}
        if ep and ep[0][1]:
            try:
                s2,h2,_=get(ep[0][1]); o['audio_acao']=h2.get('access-control-allow-origin'); o['audio_status']=s2; o['audio_type']=h2.get('content-type')
            except Exception as e: o['audio_err']=str(e)[:200]
        out[name]=o
    except Exception as e: out[name]={'url':u,'err':str(e)[:200]}
for k in ['search_inforadio','search_br']:
    for i,(n,a,f) in enumerate(out[k][:5]):
        if f: probe(f'{k}_{i}_{n}',f)
if str(out.get('br_lookup','')).startswith('http'): probe('br_lookup_feed',out['br_lookup'])
for u in ['https://www.swr.de/swraktuell-radio/nachrichten-104.html','https://swr-pd.ard-mcdn.de/swr/swraktuell-radio/nachrichten.mp3']:
    try:
        s,h,b=get(u); out['swr '+u[-25:]]={'status':s,'acao':h.get('access-control-allow-origin')}
    except Exception as e: out['swr '+u[-25:]]=str(e)
json.dump(out,open('probe/feeds_out.json','w'),ensure_ascii=False,indent=1)
