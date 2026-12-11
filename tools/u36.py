import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-36-{i}',**k)
cards=[C(1,'ein Fest / eine Party schmeißen (ugs.)','ein Fest / eine Party organisieren / machen',
   ['Zu meinem 30. Geburtstag **schmeiße** ich eine große **Party**.'],
   ge=1,forms=['schmeißen','schmiss','hat geschmissen'],fam=['das Fest','die Party','feiern'])]
lesson=deep({'id':'B2-36','level':'B2','num':36,'date':'11. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-36']
i=next(k for k,l in enumerate(d) if l['id']=='B2-35'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
k=re.sub(r'\s+',' ',re.sub('[-]','',lesson['cards'][0]['front']).lower()).strip().rstrip('.,;:!?').strip()
for lg,v in zip(['en','uk','el','fr','fa'],['to throw a party','влаштувати вечірку','κάνω πάρτι','organiser une fête (fam.)','پارتی گرفتن، جشن راه انداختن']):
    p=f'data/tr/{lg}.json'; j=json.load(open(p)); j[k]=v; json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
Z=json.load(open('data/zer.json')); z={'p':'**schmeißen** (ugs.) = werfen','s':'eine Party „hinwerfen“ = schnell organisieren','ex':'eine Party schmeißen','fam':'werfen · feiern'}
conv(z,['eine Party geben','ein Fest veranstalten'],[]); Z[k]=z; json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
G='data/grammatik.json'; g=json.load(open(G)); LL=g if isinstance(g,list) else g['topics']
t=[x for x in LL if x['id']=='konj2-verg'][0]; t['src']='B2 · Unterricht 28–36'
blk={'type':'rules','items':[
 ['Rat im Nachhinein: drei Formen','Man sagt jemandem, was besser gewesen wäre. Es gibt drei typische Formen.',
  ['A · An deiner Stelle + hätte/wäre ich + Partizip II: An deiner Stelle hätte ich den Vertrag gekündigt. · An deiner Stelle wäre ich früher losgefahren.',
   'B · Du hättest + … + Infinitiv + sollen: Du hättest den Vertrag genauer lesen sollen. (Achtung: „lesen sollen“, nicht „gelesen sollen“!)',
   'C · Du wärst / hättest besser + Partizip II: Du wärst besser mit dem Zug gefahren. · Du hättest besser vorher gefragt.']]]}
t['blocks']=[b for b in t['blocks'] if not (b.get('type')=='rules' and b['items'][0][0].startswith('Rat im Nachhinein'))]
t['blocks'].insert(3,blk)
json.dump(g,open(G,'w'),ensure_ascii=False,separators=(',',':'))
S='data/schreiben.json'; s=json.load(open(S))
for th in s['forum']['themen']:
    if th[0]=='Interview für die Mitarbeiterzeitung': th[1]='B2 · Unterricht 35–36'
s['forum']['src']='B2 · Unterricht 16–36'
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
print(k)
