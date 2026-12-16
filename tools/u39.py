import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-39-{i}',**k)
cards=[
 C(1,'schneidern + AKK (Kleidung)','= ein Kleidungsstück herstellen',
   ['Als ich fünf Jahre alt war, **hat** mir meine Mutter [A:meine erste lange Hose] **geschneidert**.'],
   notes=[['ex','Als ich fünf Jahre alt war, **hat** mir meine Mutter [A:meine erste lange Hose] **geschneidert**.'],
          ['rel','Nominalisierung: das Schneidern · die Schneiderei · der Schnitt → der Haarschnitt (= die Frisur)']],
   forms=['schneidern','schneiderte','hat geschneidert'],fam=['das Schneidern','die Schneiderei','der Schnitt','der Haarschnitt']),
 C(2,'maßschneidern + AKK','= ein Kleidungsstück herstellen, das dem Körper eines Kunden / einer Kundin exakt passt',
   ['Er trägt **maßgeschneiderte** Anzüge, wenn er auf Geschäftsreisen geht.',
    '**maßgeschneidertes** Hemd / **maßgeschneiderte** Hose / **maßgeschneiderter** Mantel'],
   notes=[['ex','Er trägt **maßgeschneiderte** Anzüge, wenn er auf Geschäftsreisen geht.'],
          ['ex','**maßgeschneidertes** Hemd / **maßgeschneiderte** Hose / **maßgeschneiderter** Mantel'],
          ['rel','Nominalisierung: die Maßschneiderei']],
   fam=['maßgeschneidert','die Maßschneiderei','das Maß']),
 C(3,'zuschneiden + AKK','= etwas (Stoffe/Holz) so schneiden, dass es eine bestimmte Länge/Breite etc. hat',
   ['Bitte **schneiden** Sie [A:das Foto] so **zu**, dass es am Ende das Format von einem Passfoto hat.'],
   notes=[['ex','Bitte **schneiden** Sie [A:das Foto] so **zu**, dass es am Ende das Format von einem Passfoto hat.'],
          ['rel','Nominalisierung: der Zuschnitt']],
   forms=['zuschneiden','schnitt zu','hat zugeschnitten'],fam=['der Zuschnitt','schneiden']),
 C(4,'messen + AKK','die Größe, Länge, Breite … von etwas feststellen',
   ['Bitte **messen** Sie [A:die Breite der Tür]. Wir wollen wissen, ob wir das Klavier durch diese Tür bringen können.'],
   notes=[['ex','Bitte **messen** Sie [A:die Breite der Tür]. Wir wollen wissen, ob wir das Klavier durch diese Tür bringen können.'],
          ['rel','das Maß = wie groß etwas ist'],
          ['rel','die Maßeinheit = Meter / Kilo / Hertz / Watt / Pferdestärke'],
          ['rel','die Maßschneiderei']],
   forms=['messen (misst)','maß','hat gemessen'],fam=['das Maß','die Maßeinheit','die Maßschneiderei'],gd=1),
 C(5,'r Klempner (-)','= jemand, der Wasserhähne etc. repariert',
   ['Der Wasserhahn in der Küche tropft. Wir müssen einen **Klempner** rufen.'],
   fam=['die Klempnerin (-nen)','der Installateur'],ge=1),
 C(6,'gering = geringfügig','= wenig',
   ['Bitte tun Sie eine **geringe** Menge von Pfeffer in die Suppe.'],
   fam=['geringfügig','verringern + AKK','die Verringerung'])]
lesson=deep({'id':'B2-39','level':'B2','num':39,'date':'16. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-39']
i=next(k for k,l in enumerate(d) if l['id']=='B2-38'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
def norm(s):
    s=re.sub('[-]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
K=[norm(c['front']) for c in lesson['cards']]
TR=[('to tailor, to sew (clothes)','шити (одяг)','ράβω (ρούχα)','coudre, confectionner (un vêtement)','دوختن (لباس)'),
 ('to make to measure, to tailor-make','шити на замовлення','ράβω επί μέτρω','faire sur mesure','سفارشی دوختن، به اندازه دوختن'),
 ('to cut to size','розкроювати, обрізати за розміром','κόβω στο σωστό μέγεθος','découper (à la bonne taille)','برش دادن به اندازه'),
 ('to measure','вимірювати','μετρώ','mesurer','اندازه گرفتن'),
 ('plumber','сантехнік','υδραυλικός','plombier','لوله‌کش'),
 ('small, slight, minor','незначний, малий','μικρός, ελάχιστος','faible, minime','کم، ناچیز')]
for li,lg in enumerate(['en','uk','el','fr','fa']):
    p=f'data/tr/{lg}.json'; j=json.load(open(p))
    for k,t in zip(K,TR): j.setdefault(k,t[li])
    json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
ZS=[({'p':'**Schneider** + **-n**','s':'als Schneider arbeiten → Kleidung herstellen','ex':'eine Hose schneidern','fam':'die Schneiderei · der Schnitt'},['nähen','anfertigen'],[]),
 ({'p':'**Maß** + **schneidern**','s':'genau nach Maß schneidern','ex':'ein maßgeschneiderter Anzug','fam':'das Maß · die Maßschneiderei'},['nach Maß anfertigen'],['von der Stange']),
 ({'p':'**zu** + **schneiden**','s':'in die richtige Form/Größe schneiden','ex':'Holz zuschneiden','fam':'der Zuschnitt'},['zurechtschneiden'],[]),
 ({'p':'**messen** → **das Maß**','s':'eine Größe feststellen','ex':'die Temperatur messen','fam':'das Maß · die Maßeinheit · die Messung'},['abmessen','ausmessen'],[]),
 ({'p':'**Klempner** = **klempern** (Blech bearbeiten) + **-er**','s':'Handwerker für Wasser- und Rohrleitungen','ex':'den Klempner rufen','fam':'die Klempnerei'},['der Installateur'],[]),
 ({'p':'**gering** + **-fügig**','s':'klein, wenig','ex':'eine geringe Menge','fam':'verringern · die Verringerung'},['wenig','klein','minimal'],['groß','viel','erheblich'])]
Z=json.load(open('data/zer.json'))
for k,(z,s,a) in zip(K,ZS):
    if k not in Z: conv(z,s,a); Z[k]=z
json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
G='data/grammatik.json'; g=json.load(open(G))
for t in g:
    if t['id']=='werden3': t['src']='B2 · Unterricht 38–39'
json.dump(g,open(G,'w'),ensure_ascii=False,separators=(',',':'))
S='data/schreiben.json'; s=json.load(open(S))
s['forum']['src']=re.sub(r'Unterricht 16–\d+','Unterricht 16–39',s['forum']['src'])
for t in s['forum']['themen']:
    if t[0].startswith('Interview'): t[1]='B2 · Unterricht 35–39'
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
KP='data/kurzvortrag.json'; kv=json.load(open(KP))
for t in kv['topics']:
    if t['id']=='t4': t['src']='B2 · Unterricht 37–39'
json.dump(kv,open(KP,'w'),ensure_ascii=False,separators=(',',':'))
print(K)
