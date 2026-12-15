import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-38-{i}',**k)
cards=[
 C(1,'abwesend (nicht da) ↔ anwesend (da)','abwesend: nicht da sein · anwesend: da sein (z. B. im Unterricht oder bei einer Besprechung)',
   ['Warum ist Peter heute **abwesend**? Ist er krank?',
    'Bei der Besprechung gestern waren leider nur drei Mitarbeitende **anwesend**. Das war zu wenig. Deshalb konnte man keine Entscheidungen treffen.'],
   notes=[['ex','Warum ist Peter heute **abwesend**? Ist er krank?'],
          ['ex','Bei der Besprechung gestern waren leider nur drei Mitarbeitende **anwesend**. Das war zu wenig. Deshalb konnte man keine Entscheidungen treffen.'],
          ['rel','Nominalisierung: die Abwesenheit ↔ die Anwesenheit → die Anwesenheitsliste (-n)']],
   fam=['die Abwesenheit','die Anwesenheit','die Anwesenheitsliste']),
 C(2,'unmöglich + Verb (als Adverb)','Man kann etwas unmöglich machen = Man kann etwas nicht machen.',
   ['Bei dem S-Bahn-Chaos **kann** man **unmöglich** pünktlich zur Arbeit gehen.',
    'Man **kann** dieses Projekt **unmöglich** innerhalb von drei Wochen fertig machen. Wir müssen deshalb mit unserem Partner über die Frist sprechen.',
    'Man **kann** in der U-Bahn-Station **unmöglich** rauchen. = Das Rauchen in der U-Bahn-Station ist verboten.'],
   notes=[['rel','Man kann etwas unmöglich machen = Man kann etwas nicht machen.'],
          ['ex','Bei dem S-Bahn-Chaos **kann** man **unmöglich** pünktlich zur Arbeit gehen.'],
          ['ex','Man **kann** dieses Projekt **unmöglich** innerhalb von drei Wochen fertig machen. Wir müssen deshalb mit unserem Partner über die Frist sprechen.'],
          ['ex','Man **kann** in der U-Bahn-Station **unmöglich** rauchen. = Das Rauchen in der U-Bahn-Station ist verboten.']],
   fam=['möglich','die Möglichkeit','auf keinen Fall']),
 C(3,'ausgesprochen + Adjektiv (als Adverb)','= sehr',
   ['Kontaktloses Bezahlen ist **ausgesprochen** hygienisch. = sehr hygienisch',
    'Ich bin **ausgesprochen** zufrieden mit Ihren Dienstleistungen.'],
   fam=['sehr','besonders','äußerst']),
 C(4,'verringern + AKK','= reduzieren: kleiner oder weniger machen',
   ['PASSIV: Durch die neue Software **wurde** [A:die Arbeit] in der Buchhaltung **verringert**.'],
   forms=['verringern','verringerte','hat verringert'],fam=['gering','die Verringerung','reduzieren']),
 C(5,'sich verringern','= sich reduzieren: kleiner oder weniger werden',
   ['Durch die neue Software **hat sich** die Arbeit in der Buchhaltung **verringert**.',
    'Durch die ökonomische Krise **hat sich** die Zahl der Festanstellungen in unserem Betrieb deutlich **verringert**.',
    'Durch die längeren Pausen **hat sich** der Arbeitsstress **verringert**.',
    'Weil ich gleich zwanzig Laptops für unseren Betrieb bestellt habe, **hat sich** der Preis pro Laptop **verringert**.'],
   notes=[['rel','REFLEXIV: Das Subjekt (z. B. die Arbeit, der Preis) wird selbst weniger.'],
          ['ex','Durch die neue Software **hat sich** die Arbeit in der Buchhaltung **verringert**.'],
          ['ex','Durch die ökonomische Krise **hat sich** die Zahl der Festanstellungen in unserem Betrieb deutlich **verringert**.'],
          ['ex','Durch die längeren Pausen **hat sich** der Arbeitsstress **verringert**.'],
          ['ex','Weil ich gleich zwanzig Laptops für unseren Betrieb bestellt habe, **hat sich** der Preis pro Laptop **verringert**.']],
   forms=['sich verringern','verringerte sich','hat sich verringert'],fam=['verringern + AKK','sich reduzieren','sinken'])]
lesson=deep({'id':'B2-38','level':'B2','num':38,'date':'15. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-38']
i=next(k for k,l in enumerate(d) if l['id']=='B2-37'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
def norm(s):
    s=re.sub('[-]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
K=[norm(c['front']) for c in lesson['cards']]
TR=[('absent ↔ present','відсутній ↔ присутній','απών ↔ παρών','absent ↔ présent','غایب ↔ حاضر'),
 ('impossibly, can’t possibly (+ verb)','ніяк не (можна)','αδύνατον να (+ ρήμα)','impossible de, ne … absolument pas','به هیچ وجه نمی‌توان'),
 ('extremely, decidedly (+ adjective)','надзвичайно','εξαιρετικά','extrêmement, particulièrement','بسیار، فوق‌العاده'),
 ('to reduce','зменшувати','μειώνω','réduire','کاهش دادن'),
 ('to decrease','зменшуватися','μειώνομαι','diminuer, se réduire','کاهش یافتن، کم شدن')]
for li,lg in enumerate(['en','uk','el','fr','fa']):
    p=f'data/tr/{lg}.json'; j=json.load(open(p))
    for k,t in zip(K,TR): j.setdefault(k,t[li])
    json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
ZS=[({'p':'**ab** (weg) + **wesend** ↔ **an** (da) + **wesend**','s':'weg sein ↔ da sein','ex':'im Unterricht anwesend sein','fam':'die Abwesenheit · die Anwesenheit'},['fehlen'],['anwesend']),
 ({'p':'**un-** + **möglich**','s':'nicht möglich','ex':'Das kann ich unmöglich schaffen.','fam':'möglich · die Möglichkeit'},['auf keinen Fall'],['problemlos']),
 ({'p':'**aus** + **sprechen** → **ausgesprochen**','s':'„deutlich gesagt“ → sehr','ex':'ausgesprochen freundlich','fam':'aussprechen · die Aussprache'},['sehr','äußerst','besonders'],['kaum']),
 ({'p':'**ver-** + **gering** + **-ern**','s':'geringer machen','ex':'die Kosten verringern','fam':'gering · die Verringerung'},['reduzieren','senken'],['erhöhen','vergrößern']),
 ({'p':'**sich** + **ver-** + **gering** + **-ern**','s':'geringer werden','ex':'Der Stress hat sich verringert.','fam':'gering · die Verringerung'},['sich reduzieren','sinken','abnehmen'],['steigen','zunehmen'])]
Z=json.load(open('data/zer.json'))
for k,(z,s,a) in zip(K,ZS):
    if k not in Z: conv(z,s,a); Z[k]=z
json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
# Grammatik: Drei Varianten von werden
G='data/grammatik.json'; g=json.load(open(G)); g=[t for t in g if t['id']!='werden3']
Y=lambda s:''+s+''
g.append({'id':'werden3','title':'Drei Varianten des Verbs werden','sub':'Transformation · Passiv · Futur – schau ans Satzende!','src':'B2 · Unterricht 38',
 'blocks':[
  {'type':'rules','items':[
   ['Der Trick: Was steht am Ende?','Das Wort am Satzende zeigt, welches „werden“ es ist.',[]],
   ['werden (1) – Transformation','Am Ende: Nomen oder Adjektiv · Präteritum: wurde · Perfekt: ist geworden',[
     'Er wird am Ende seines Studiums '+Y('Arzt')+'.','Er wurde am Ende seines Studiums Arzt.',
     'Er wird in Stresssituationen immer schnell '+Y('nervös')+'.','Er ist in Stresssituationen immer nervös \ue005ge\ue006worden.']],
   ['werden (2) – Passiv','Am Ende: Partizip · Präteritum: wurde · Perfekt: ist + Partizip + worden',[
     'Das Kind wird '+Y('abgeholt')+'.','Das Kind wurde abgeholt.','Das Kind ist abgeholt worden.']],
   ['werden (3) – Futur','Am Ende: Infinitiv',[
     'Wir werden nächsten Montag gemeinsam ins Kino gehen.']]]},
  {'type':'table','head':['Tafel','Am Ende','Präteritum · Perfekt'],'rows':[
   ['Transformation','Nomen / Adjektiv','wurde · ist geworden'],
   ['Passiv','Partizip','wurde · ist + Partizip + worden'],
   ['Futur','Infinitiv','–']]},
  {'type':'rules','items':[
   ['Achtung: geworden oder worden?','geworden (mit ge-) nur bei Transformation · worden (ohne ge-) nur im Passiv.',[
     'Sie ist Ärztin geworden. (Transformation)','Das Haus ist gebaut worden. (Passiv)']]]}],
 'drill':[
  ['Er wird Lehrer. – Welches werden?','Transformation','am Ende: Nomen'],
  ['Es wird schon dunkel. – Welches werden?','Transformation','am Ende: Adjektiv'],
  ['Die Briefe werden heute verschickt. – Welches werden?','Passiv','am Ende: Partizip'],
  ['Morgen werde ich früher aufstehen. – Welches werden?','Futur','am Ende: Infinitiv'],
  ['Er wird nervös. → Perfekt','Er ist nervös geworden.','Transformation: ge-worden'],
  ['Das Kind wird abgeholt. → Perfekt','Das Kind ist abgeholt worden.','Passiv: worden ohne ge-'],
  ['Sie wird Ärztin. → Präteritum','Sie wurde Ärztin.','wurde'],
  ['Das Auto wird repariert. → Präteritum','Das Auto wurde repariert.','wurde + Partizip']]})
json.dump(g,open(G,'w'),ensure_ascii=False,separators=(',',':'))
# Quellen erweitern
S='data/schreiben.json'; s=json.load(open(S))
s['forum']['src']=re.sub(r'Unterricht 16–\d+','Unterricht 16–38',s['forum']['src'])
for t in s['forum']['themen']:
    if t[0].startswith('Interview'): t[1]='B2 · Unterricht 35–38'
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
KP='data/kurzvortrag.json'; kv=json.load(open(KP))
for t in kv['topics']:
    if t['id']=='t4': t['src']='B2 · Unterricht 37–38'
json.dump(kv,open(KP,'w'),ensure_ascii=False,separators=(',',':'))
print(K)
