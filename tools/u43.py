import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-43-{i}',**k)
cards=[
 C(1,'r Stoff (-e)','1. Material 2. verschiedene Textilien wie Baumwolle / Seide / Leinen etc.',
   ['Aus welchem **Stoff** ist dieses Hemd? – Aus Baumwolle.'],
   notes=[['rel','1. Material: r Werkstoff · r Kunststoff · atmosphärische Gase: r Wasserstoff (H₂) – r Sauerstoff (O₂) – s Kohlendioxid (CO₂) – r Stickstoff (N)'],['rel','2. Textilien: s Stoffgeschäft / r Stoffladen · r Stoffhändler'],['ex','Aus welchem **Stoff** ist dieses Hemd? – Aus Baumwolle.']],
   fam=['r Werkstoff','r Kunststoff','r Sauerstoff','r Stoffladen'],ge=1),
 C(2,'r Werkstoff (-e)','= Material, aus dem man Industrieprodukte herstellt, wie Eisen / Stahl / Titan / Holz etc.',
   ['Holz ist ein nachwachsender **Werkstoff**.'],parent='r Stoff (-e)',fam=['r Stoff','s Material'],ge=1),
 C(3,'r Kunststoff (-e)','= von Menschen produzierte Materialien wie Plastik / Nylon / Acryl etc.',
   ['Viele Verpackungen sind aus **Kunststoff**.'],parent='r Stoff (-e)',fam=['r Stoff','s Plastik'],ge=1),
 C(4,'outsourcen + AKK','= auslagern',
   ['Da wir zu viele Aufträge erhalten, müssen wir den Versand der bestellten Waren **outsourcen**.','Da wir zu viele Aufträge erhielten, haben wir den Versand der bestellten Waren **outgesourct**.'],
   forms=['outsourcen','sourcte out','hat outgesourct'],fam=['auslagern','s Outsourcing'],gd=1),
 C(5,'etwas rechnet sich','= etwas lohnt sich (finanziell)',
   ['Ein eigenes Auto **rechnet sich** in München kaum – die Parkplätze sind zu teuer.'],
   fam=['sich lohnen','rentabel sein'],ge=1)]
lesson=deep({'id':'B2-43','level':'B2','num':43,'date':'22. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-43']
i=next(k for k,l in enumerate(d) if l['id']=='B2-42'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
def norm(s):
    s=re.sub('[\ue000-\ue0ff]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
K=[norm(c['front']) for c in lesson['cards']]
TR=[('material; fabric, cloth','матеріал; тканина','υλικό· ύφασμα','matière; tissu','ماده، جنس؛ پارچه'),
 ('(raw) material, engineering material','конструкційний матеріал','υλικό (βιομηχανικό)','matériau','مادهٔ اولیهٔ صنعتی'),
 ('plastic, synthetic material','пластмаса, синтетичний матеріал','πλαστικό, συνθετικό υλικό','plastique, matière synthétique','پلاستیک، مادهٔ مصنوعی'),
 ('to outsource','передавати на аутсорсинг','αναθέτω σε τρίτους','externaliser, sous-traiter','برون‌سپاری کردن'),
 ('something pays off (financially)','щось окупається','κάτι αποδίδει (οικονομικά)','quelque chose est rentable','چیزی به‌صرفه است (از نظر مالی)')]
for li,lg in enumerate(['en','uk','el','fr','fa']):
    p=f'data/tr/{lg}.json'; j=json.load(open(p))
    for k,t in zip(K,TR): j.setdefault(k,t[li])
    json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
ZS=[({'p':'**Stoff**','s':'Material / Textil','ex':'Der Stoff ist weich.','fam':'Werkstoff · Kunststoff'},['das Material','das Gewebe'],[]),
 ({'p':'**Werk** + **Stoff**','s':'Material für die Industrie','ex':'Stahl ist ein Werkstoff.','fam':'Stoff'},['das Material'],[]),
 ({'p':'**Kunst** + **Stoff**','s':'künstliches Material','ex':'Die Tüte ist aus Kunststoff.','fam':'Stoff'},['das Plastik'],['der Naturstoff']),
 ({'p':'**out** + **sourcen**','s':'nach außen geben','ex':'Wir sourcen die IT out.','fam':'Outsourcing'},['auslagern'],['selbst machen']),
 ({'p':'**sich** + **rechnen**','s':'finanziell lohnend sein','ex':'Das rechnet sich nicht.','fam':'die Rechnung'},['sich lohnen','sich auszahlen'],['ein Verlustgeschäft sein'])]
Z=json.load(open('data/zer.json'))
for k,(z,s,a) in zip(K,ZS):
    if k not in Z: conv(z,s,a); Z[k]=z
json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
# E-Mail-Modell Kohlmann
Y,E='\ue004\ue000'[0],'\ue000'
S='data/schreiben.json'; s=json.load(open(S))
s['email']['models']=[m for m in s['email']['models'] if m.get('who')!='Kohlmann']
s['email']['models'].insert(0,{'title':'Lieferung von Lastenfahrrädern','src':'B2 · Unterricht 43','short':'Fahrräder','who':'Kohlmann','lines':[
 'An: Kohlmann','Cc: Glück','Betreff: Lieferung von Lastenfahrrädern','','Sehr geehrter Herr Kohlmann,','',
 f'gerade eben habe ich von Ihrer Beschwerde erfahren, dass Sie Probleme mit unserem Service hatten. Wir verstehen Ihren Ärger und entschuldigen uns aufrichtig.','',
 f'Momentan gibt es bei uns einen Personalengpass im Kundenservice. {Y}Deshalb kam es leider zu den Kommunikationspannen, die Sie in Ihrer Beschwerde erwähnen.{E} Inzwischen haben wir neues Personal eingestellt. {Y}Deshalb rechnen wir nicht damit, dass künftig solche Pannen wieder vorkommen.{E}','',
 f'Inzwischen wurden uns die Bauteile der Lastenfahrräder von unserem inländischen Anbieter verschickt und sind gestern eingetroffen. {Y}Wir freuen uns, Ihnen mitteilen zu können, dass{E} Sie die Fahrräder innerhalb der nächsten zwei Tage erhalten.','',
 f'Ich bedanke mich für Ihr Verständnis und hoffe auf eine {Y}pannenfreie Zusammenarbeit in Zukunft{E}. Für eventuelle weitere Fragen stehe ich selbstverständlich gern zur Verfügung.','',
 'Mit freundlichen Grüßen','[Vorname] + [Familienname]']})
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
# Kurzvortrag Thema 5
KP='data/kurzvortrag.json'; k=json.load(open(KP)); k['topics']=[t for t in k['topics'] if t['id']!='t5']
k['topics'].append({'id':'t5','short':'Thema 5: Arbeitssuche','title':'Kurzvortrag · Thema 5: Arbeitssuche','src':'B2 · Unterricht 43',
 'task':'Beschreiben Sie das Vorgehen bei der Arbeitssuche für ein Land Ihrer Wahl (z. B. Angebote finden, Erstkontakt, Bewerbungsunterlagen oder -gespräch).',
 'parts':[
  {'id':'einleitung','title':'Einleitung','head':'i. Einleitung (ca. 15 Sekunden)','sec':15,'rm':[['','In meinem Kurzvortrag möchte ich gerne über die Arbeitssuche in Deutschland (oder in meinem Heimatland, der Türkei / Afghanistan / Indien / dem Jemen) sprechen.']]},
  {'id':'struktur','title':'Strukturankündigung','head':'ii. Strukturankündigung (ca. 30 Sekunden)','sec':30,'rm':[['','Zuerst möchte ich kurz die wichtigsten Schritte bei der Jobsuche aufzählen.'],['','Dann werde ich die einzelnen Schritte erläutern.'],['','Abschließend ziehe ich ein Fazit.']]},
  {'id':'hauptteil','title':'Hauptteil','head':'iii. Hauptteil des Vortrags (ca. 1 Minute)','sec':60,'rm':[['a','Die Schritte bei der Arbeitssuche aufzählen'],['b','Die einzelnen Schritte erläutern'],
    ['1','Stellenangebot suchen und finden: fragen, ob das Angebot und meine Qualifikation passen'],
    ['2','Bewerbung schreiben → Bewerbungspaket zusammenstellen: Anschreiben (Bewerbungsbrief) · Lebenslauf anfertigen · Dokumente ordnen · losschicken'],
    ['3','Warten auf die Einladung zum Vorstellungsgespräch: Vorbereitung auf das Vorstellungsgespräch · das Vorstellungsgespräch']]},
  {'id':'schluss','title':'Schluss / Fazit','head':'iv. Schluss (ca. 15 Sekunden)','sec':15,'rm':[['','Alles in allem möchte ich festhalten / betonen / hervorheben, dass eine gute Qualifikation / solide Fachkenntnisse / ausreichende Berufserfahrung der wichtigste Faktor für eine erfolgreiche Jobsuche ist.']]}],
 'phrases':['in meinem Kurzvortrag','möchte ich gerne über … sprechen','die Arbeitssuche','zuerst','die wichtigsten Schritte','aufzählen','dann werde ich','die einzelnen Schritte erläutern','abschließend','ziehe ich ein Fazit','ein Stellenangebot finden','ein Bewerbungspaket zusammenstellen','einen Lebenslauf anfertigen','das Vorstellungsgespräch','alles in allem','möchte ich festhalten, dass','der wichtigste Faktor'],
 'model':None,
 'mine':{'title':'Mein Vortrag: Arbeitssuche in Deutschland','note':'Entwurf von Claude nach den Redemitteln aus dem Unterricht. Passe ihn an dich an – deine Änderungen werden gespeichert.','parts':{
  'einleitung':'In meinem Kurzvortrag möchte ich gerne über die Arbeitssuche in Deutschland sprechen.',
  'struktur':'Zuerst möchte ich kurz die wichtigsten Schritte bei der Jobsuche aufzählen. Dann werde ich die einzelnen Schritte erläutern. Abschließend ziehe ich ein Fazit.',
  'hauptteil':'Bei der Arbeitssuche gibt es drei wichtige Schritte: das Stellenangebot, die Bewerbung und das Vorstellungsgespräch. Zuerst sucht man ein passendes Stellenangebot, zum Beispiel online oder über die Agentur für Arbeit. Dabei sollte man prüfen, ob das Angebot und die eigene Qualifikation zusammenpassen. Danach stellt man ein Bewerbungspaket zusammen: Man schreibt ein Anschreiben, fertigt einen Lebenslauf an, ordnet die Zeugnisse und schickt alles los. Wenn die Firma Interesse hat, bekommt man eine Einladung zum Vorstellungsgespräch. Darauf sollte man sich gut vorbereiten, zum Beispiel über die Firma informieren und typische Fragen üben.',
  'schluss':'Alles in allem möchte ich festhalten, dass eine gute Qualifikation der wichtigste Faktor für eine erfolgreiche Jobsuche ist.'}}})
json.dump(k,open(KP,'w'),ensure_ascii=False,separators=(',',':'))
print(K)
