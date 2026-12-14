import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-37-{i}',**k)
NVV='Nomen-Verb-Verbindung'
I='Idiomatische Sätze'
cards=[
 C(1,'Position beziehen + in Bezug auf + AKK / in bestimmten Fragen','klar die eigene Meinung formulieren: Ist man dafür oder dagegen?',
   ['Die Politiker müssen in Bezug auf [A:den Klimawandel] **Position beziehen**. = Die Politiker müssen **Position beziehen** in Bezug auf [A:den Klimawandel].',
    'Manchmal kann man nicht neutral bleiben. In Menschenrechtsfragen muss man **Position beziehen**.'],
   forms=['beziehen','bezog','hat bezogen'],fam=['die Position','Stellung nehmen','sich positionieren']),
 C(2,'sich beziehen auf + AKK','über ein bestimmtes Thema sprechen, wenn man eine Meinung äußert oder etwas kritisiert',
   ['Bei der gestrigen Sitzung **hat sich** der Geschäftsführer [A:auf die ökonomische Krise unseres Unternehmens] **bezogen**.',
    'A: Peter, ich habe Probleme mit dir. – B: **Worauf beziehst du dich**?'],
   forms=['sich beziehen','bezog sich','hat sich bezogen'],fam=['der Bezug','in Bezug auf','diesbezüglich']),
 C(3,'in Bezug auf + AKK','= im Zusammenhang mit + DAT = im Kontext von + DAT',
   ['**In Bezug auf** [A:die Mieten] ist München eine ziemlich teure Großstadt.',
    '**In Bezug auf** [A:das selbstständige Schreiben] von Texten ist die B2-Prüfung ziemlich schwer.'],
   notes=[['rel','= im Zusammenhang mit + DAT = im Kontext von + DAT'],
          ['ex','**In Bezug auf** [A:die Mieten] ist München eine ziemlich teure Großstadt.'],
          ['ex','**In Bezug auf** [A:das selbstständige Schreiben] von Texten ist die B2-Prüfung ziemlich schwer.']],
   fam=['sich beziehen auf','der Bezug','bezüglich + GEN']),
 C(4,'diesbezüglich','in Bezug auf dieses Thema, worüber wir gerade gesprochen haben',
   ['Unser Konzern hat momentan eine finanzielle Krise. Gestern hat der Geschäftsführer **diesbezüglich** reinen Wein eingeschenkt.'],
   fam=['in Bezug auf','bezüglich + GEN','dazu']),
 C(5,'eine Frage stellen','etwas fragen',
   ['Darf ich Ihnen nach dem Vortrag noch [A:eine Frage] **stellen**?'],
   label=NVV,gd=1,ge=1,forms=['stellen','stellte','hat gestellt'],fam=['fragen','die Antwort']),
 C(6,'eine Entscheidung treffen','sich entscheiden',
   ['Bis Freitag muss ich [A:eine Entscheidung] **treffen**: Nehme ich die Stelle in Hamburg an oder nicht?'],
   label=NVV,gd=1,ge=1,forms=['treffen','traf','hat getroffen'],fam=['entscheiden','sich entscheiden für + AKK']),
 C(7,'Maßnahmen ergreifen','etwas Konkretes tun, um ein Problem zu lösen',
   ['Die Firma **ergreift** [A:Maßnahmen] gegen die hohen Energiekosten.'],
   label=NVV,gd=1,ge=1,forms=['ergreifen','ergriff','hat ergriffen'],fam=['die Maßnahme','handeln']),
 C(8,'einen Beruf ergreifen','einen Beruf wählen und anfangen, in diesem Beruf zu arbeiten',
   ['Nach dem Abitur möchte sie [A:einen sozialen Beruf] **ergreifen**.'],
   label=NVV,gd=1,ge=1,forms=['ergreifen','ergriff','hat ergriffen'],fam=['die Berufswahl','einen Beruf ausüben']),
 C(9,'Bescheid geben / sagen + DAT','jemanden informieren',
   ['Kannst du [D:mir] kurz **Bescheid geben**, wenn du angekommen bist?'],
   label=NVV,gd=1,ge=1,forms=['geben','gab','hat gegeben'],fam=['informieren','Bescheid wissen']),
 C(10,'Kontakt aufnehmen + mit + DAT','sich bei jemandem melden, um zu sprechen oder zusammenzuarbeiten',
   ['Bitte **nehmen** Sie [D:mit unserer Personalabteilung] **Kontakt auf**.'],
   label=NVV,gd=1,ge=1,forms=['aufnehmen','nahm auf','hat aufgenommen'],fam=['kontaktieren','sich melden bei + DAT']),
 C(11,'um den heißen Brei herumreden','etwas nicht direkt sagen, weil man aus irgendeinem Grund Angst hat',
   ['A: Na ja, die Deutschen haben schon ihre Gründe, Probleme mit Ausländern zu haben. – B: Bitte **rede nicht um den heißen Brei herum**. Was meinst du genau?',
    'A: Papa, ich möchte bald einen Kletterkurs machen. Die Ausrüstung ist ziemlich teuer. – B: Peter, **rede nicht um den heißen Brei herum**. Brauchst du Geld?'],
   sec=I,forms=['herumreden','redete herum','hat herumgeredet'],fam=['Tacheles reden','direkt sein']),
 C(12,'[D:jemandem] reinen Wein einschenken','jemandem eine unangenehme Wahrheit sagen',
   ['Peter hat seit einem Jahr eine Affäre. Gestern hat er [D:seiner Frau] **reinen Wein eingeschenkt**. Seitdem haben sie eine Ehekrise.',
    'Auf dem Meeting hat unser Geschäftsführer endlich **reinen Wein eingeschenkt** und uns von der finanziellen Krise erzählt. Wahrscheinlich werden die neuen Kolleg:innen ihren Job verlieren.'],
   sec=I,forms=['einschenken','schenkte ein','hat eingeschenkt'],fam=['die Wahrheit sagen','Tacheles reden']),
 C(13,'Tacheles reden','etwas Unangenehmes direkt sagen',
   ['Also, wir sind meiner Meinung nach immer zu diplomatisch miteinander. Lasst uns bitte miteinander **Tacheles reden**.',
    'Endlich hat unser Geschäftsführer gestern bei der Sitzung **Tacheles geredet**. Unser Konzern hat momentan eine schwere Krise.'],
   sec=I,forms=['reden','redete','hat geredet'],fam=['reinen Wein einschenken','um den heißen Brei herumreden'])]
lesson=deep({'id':'B2-37','level':'B2','num':37,'date':'12. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-37']
i=next(k for k,l in enumerate(d) if l['id']=='B2-36'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
def norm(s):
    s=re.sub('[-]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
K=[norm(c['front']) for c in lesson['cards']]
TR=[('to take a position (on)','зайняти позицію (щодо)','παίρνω θέση (για)','prendre position (sur)','موضع گرفتن (دربارهٔ)'),
 ('to refer to','посилатися на, мати на увазі','αναφέρομαι σε','se référer à','اشاره کردن به، منظور داشتن'),
 ('with regard to','щодо, стосовно','όσον αφορά','en ce qui concerne','در رابطه با'),
 ('in this regard','з цього приводу','σχετικά με αυτό','à ce sujet','در این باره'),
 ('to ask a question','поставити питання','κάνω μια ερώτηση','poser une question','سؤال پرسیدن'),
 ('to make a decision','ухвалити рішення','παίρνω μια απόφαση','prendre une décision','تصمیم گرفتن'),
 ('to take measures','вжити заходів','λαμβάνω μέτρα','prendre des mesures','اقدام کردن'),
 ('to take up a profession','обрати професію','ακολουθώ ένα επάγγελμα','embrasser une profession','شغلی را انتخاب کردن'),
 ('to let sb. know','повідомити','ενημερώνω','prévenir, informer','خبر دادن'),
 ('to get in touch with','зв\'язатися з','έρχομαι σε επαφή με','prendre contact avec','تماس گرفتن با'),
 ('to beat around the bush','ходити навколо та довкола','τα λέω με περιστροφές','tourner autour du pot','حاشیه رفتن، طفره رفتن'),
 ('to come clean (with sb.)','сказати гірку правду','λέω την πικρή αλήθεια','dire ses quatre vérités','حقیقت تلخ را گفتن'),
 ('to talk straight','говорити прямо','μιλάω ξεκάθαρα','parler franchement','رک و صریح حرف زدن')]
for lg_i,lg in enumerate(['en','uk','el','fr','fa']):
    p=f'data/tr/{lg}.json'; j=json.load(open(p))
    for k,t in zip(K,TR): j[k]=t[lg_i]
    json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
ZS=[({'p':'**die Position** + **beziehen**','s':'einen Platz (Meinung) einnehmen','ex':'klar Position beziehen','fam':'die Position · Stellung nehmen'},['Stellung nehmen'],['neutral bleiben']),
 ({'p':'**sich** + **be-** + **ziehen** + **auf**','s':'eine Linie zu einem Thema ziehen','ex':'Worauf beziehst du dich?','fam':'der Bezug · diesbezüglich'},['meinen','ansprechen'],[]),
 ({'p':'**in** + **der Bezug** + **auf**','s':'mit Verbindung zu einem Thema','ex':'in Bezug auf die Kosten','fam':'bezüglich · sich beziehen'},['bezüglich','hinsichtlich'],[]),
 ({'p':'**dies** + **bezüglich**','s':'in Bezug auf dieses Thema','ex':'Diesbezüglich habe ich eine Frage.','fam':'bezüglich · in Bezug auf'},['dazu','hierzu'],[]),
 ({'p':'**die Frage** + **stellen**','s':'eine Frage „hinstellen“','ex':'eine Frage an den Lehrer stellen','fam':'fragen · die Antwort'},['fragen'],['antworten']),
 ({'p':'**die Entscheidung** + **treffen**','s':'zu einem Ergebnis kommen','ex':'eine schnelle Entscheidung treffen','fam':'entscheiden'},['sich entscheiden'],[]),
 ({'p':'**die Maßnahme** + **ergreifen**','s':'eine Maßnahme „in die Hand nehmen“','ex':'sofort Maßnahmen ergreifen','fam':'die Maßnahme · greifen'},['handeln'],['abwarten']),
 ({'p':'**der Beruf** + **ergreifen**','s':'einen Beruf „nehmen“ und beginnen','ex':'einen technischen Beruf ergreifen','fam':'die Berufswahl'},['einen Beruf wählen'],[]),
 ({'p':'**der Bescheid** + **geben / sagen**','s':'eine Information weitergeben','ex':'Sag mir bitte Bescheid!','fam':'Bescheid wissen'},['informieren','benachrichtigen'],[]),
 ({'p':'**der Kontakt** + **auf** + **nehmen**','s':'eine Verbindung beginnen','ex':'mit der Firma Kontakt aufnehmen','fam':'kontaktieren'},['sich melden'],['den Kontakt abbrechen']),
 ({'p':'**um** + **der heiße Brei** + **herum** + **reden**','s':'wie um heißes Essen herum: nicht direkt zum Punkt kommen','ex':'Red nicht lange herum!','fam':'herumreden'},['ausweichen'],['Tacheles reden','zur Sache kommen']),
 ({'p':'**rein** + **der Wein** + **ein** + **schenken**','s':'„sauberen“ Wein geben = die ganze Wahrheit sagen','ex':'Ich muss dir reinen Wein einschenken.','fam':'die Wahrheit sagen'},['offen sagen','gestehen'],['verschweigen']),
 ({'p':'**Tacheles** (jiddisch: Ziel, Zweck) + **reden**','s':'direkt zum Ziel sprechen','ex':'Jetzt reden wir mal Tacheles.','fam':'Klartext reden'},['Klartext reden','offen reden'],['um den heißen Brei herumreden'])]
Z=json.load(open('data/zer.json'))
for k,(z,s,a) in zip(K,ZS): conv(z,s,a); Z[k]=z
json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
# Forum: Quellen erweitern
S='data/schreiben.json'; s=json.load(open(S))
s['forum']['src']=re.sub(r'Unterricht 16–\d+','Unterricht 16–37',s['forum']['src'])
for t in s['forum']['themen']:
    if t[0].startswith('Interview'): t[1]='B2 · Unterricht 35–37'
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
print(K)
# Kurzvortrag 4: Ein berufliches Vorbild (Redemittel aus dem Protokoll U37)
KP='data/kurzvortrag.json'; kv=json.load(open(KP))
kv['topics']=[t for t in kv['topics'] if t['id']!='t4']
kv['topics'].append({'id':'t4','short':'Thema 4: Ein berufliches Vorbild','title':'Kurzvortrag · Thema 4: Ein berufliches Vorbild','src':'B2 · Unterricht 37',
 'task':'Beschreiben Sie eine Person aus Ihrem Umfeld, die für Sie ein berufliches Vorbild ist (z. B. Beziehung zu dieser Person, Eigenschaften, Einfluss auf Sie).',
 'parts':[
  {'id':'einleitung','title':'Einleitung','head':'i. Einleitung (ca. 15 Sekunden)','sec':15,'rm':[
    ['a','In meinem Kurzvortrag möchte ich über (meinen Vater / meine Großmutter) sprechen, der/die für mich ein wichtiges berufliches Vorbild ist.'],
    ['b','In meinem Kurzvortrag geht es um (meinen Vater / meine Großmutter), der/die für mich ein wichtiges berufliches Vorbild ist.']]},
  {'id':'struktur','title':'Strukturankündigung','head':'ii. Strukturankündigung (ca. 30 Sekunden)','sec':30,'rm':[
    ['','Zuerst möchte ich kurz meinen Beruf / meinen Wunschberuf benennen.'],
    ['','Dann werde ich mein … als (mein) berufliches Vorbild vorstellen.'],
    ['','Dabei werde ich einige Persönlichkeitsmerkmale von ihr/ihm aufzählen und meine konkrete Beziehung zu ihr/ihm schildern.'],
    ['','Abschließend werde ich ein Fazit ziehen.']]},
  {'id':'hauptteil','title':'Hauptteil','head':'iii. Hauptteil des Vortrags (ca. 1 Minute)','sec':60,'rm':[
    ['1a','Ich bin von Beruf … (aus Kurzvortrag 3!)'],
    ['1b','Ich möchte gern einen Beruf als … ausüben. (aus Kurzvortrag 3!)'],
    ['2','Ein wichtiges Vorbild für meinen Beruf / meine Berufsidee ist mein Vater / meine Mutter / meine Tante / meine erste Chefin …'],
    ['Persönlichkeitsmerkmale','Welche Qualitäten hat er oder sie? Wie sind diese Qualitäten wichtig für den Beruf?'],
    ['Beziehung','Was ist meine Beziehung zu meinem Vorbild? Warum inspiriert mich mein Vorbild?'],
    ['Ideen: Berufe','Modedesignerin · Dolmetscherin · Buchhalterin · Systemadministrator · Kellnerin · Busfahrer · Kundenbetreuerin · Grundschullehrerin · Psychologin · Lehrerin · Fußballspieler · Möbeltischlerin'],
    ['Ideen: Personen','Tante · Mutter/Vater · Bruder/Schwester · Freundin/Freund · Kollegin · meine eigene Grundschullehrerin']]},
  {'id':'schluss','title':'Schluss / Fazit','head':'iv. Schluss (ca. 15 Sekunden)','sec':15,'rm':[
    ['','Abschließend möchte ich betonen, dass mich mein berufliches Vorbild bis heute inspiriert und orientiert.'],
    ['','Er/Sie hat mir gezeigt, dass Eigenschaften wie Motivation / Kreativität / Engagement … der Weg zum beruflichen Erfolg ist/sind.']]}],
 'phrases':['in meinem Kurzvortrag','möchte ich über … sprechen','geht es um','ein wichtiges berufliches Vorbild','zuerst','meinen Wunschberuf benennen','dann werde ich','als berufliches Vorbild vorstellen','dabei','Persönlichkeitsmerkmale aufzählen','meine konkrete Beziehung schildern','abschließend','ein Fazit ziehen','einen Beruf ausüben','möchte ich betonen, dass','inspiriert und orientiert','der Weg zum beruflichen Erfolg'],
 'model':None,
 'mine':{'title':'Mein Vortrag: mein berufliches Vorbild','note':'Entwurf von Claude nach den Redemitteln aus dem Unterricht. Passe ihn an dich an – deine Änderungen werden gespeichert.',
  'parts':{'einleitung':'In meinem Kurzvortrag möchte ich über meinen Physiklehrer aus der Schule sprechen, der für mich ein wichtiges berufliches Vorbild ist.',
   'struktur':'Zuerst möchte ich kurz meinen Wunschberuf benennen. Dann werde ich meinen Physiklehrer als mein berufliches Vorbild vorstellen. Dabei werde ich einige Persönlichkeitsmerkmale von ihm aufzählen und meine konkrete Beziehung zu ihm schildern. Abschließend werde ich ein Fazit ziehen.',
   'hauptteil':'Ich möchte gern einen Beruf als Physiklehrer an einem Gymnasium ausüben. Ein wichtiges Vorbild für meine Berufsidee ist mein Physiklehrer aus der Schule. Er war sehr geduldig und konnte schwierige Themen einfach und spannend erklären. Außerdem war er immer gut vorbereitet und hat jede Frage ernst genommen. Diese Qualitäten sind für einen Lehrer sehr wichtig, denn Schülerinnen und Schüler lernen nur gut, wenn sie keine Angst vor Fehlern haben. Er hat mich oft ermutigt, an Wettbewerben teilzunehmen. Deshalb inspiriert er mich bis heute: Ich möchte meinen Schülern später genauso viel Freude an der Physik zeigen.',
   'schluss':'Abschließend möchte ich betonen, dass mich mein berufliches Vorbild bis heute inspiriert und orientiert. Er hat mir gezeigt, dass Eigenschaften wie Geduld und Engagement der Weg zum beruflichen Erfolg sind.'}}})
json.dump(kv,open(KP,'w'),ensure_ascii=False,separators=(',',':'))
print('kv',[t['id'] for t in kv['topics']])
