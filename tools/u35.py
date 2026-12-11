import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-35-{i}',**k)
cards=[
 C(1,'jemanden herausfordern + zu + [D:DAT] / + Komma + Nebensatz','jemanden zum Kampf einladen',
   ['Peter dachte, dass ich noch nicht sehr gut Schach spielen kann. Deshalb **forderte** er mich vor ein paar Tagen [D:zu einer Partie] **heraus**. Ich habe gewonnen.',
    'Wir müssen immer sehr wach bleiben. Denn die Konkurrenz **fordert** uns immer wieder **heraus**, unsere Produkte zu verbessern.',
    'Der Lehrer **hat** uns **herausgefordert**, einen fehlerfreien Text zu schreiben.'],
   forms=['herausfordern','forderte heraus','hat herausgefordert'],fam=['die Herausforderung','fordern','die Forderung']),
 C(2,'e Herausforderung (-en)','ein schwieriges Problem',
   ['Der Klimawandel ist die größte globale **Herausforderung** für die Politik von heute.','Die B2-Prüfung ist zwar eine große **Herausforderung**. Aber wir schaffen es.'],
   label='Nominalisierung',fam=['herausfordern','das Problem','die Aufgabe']),
 C(3,'e Partie (-n)','ein einzelnes Spiel in einem größeren Spiel',
   ['In diesem Schachturnier bestehen die Spiele jeweils aus drei **Partien**.'],
   fam=['das Spiel','das Turnier','die Runde']),
 C(4,'breit ↔ eng','breit = von links nach rechts viel Platz; eng = wenig Platz',
   ['eine **breite** Straße · ein **breiter** Fluss · ein **breiter** Flur'],
   notes=[['ex','eine **breite** Straße'],['ex','ein **breiter** Fluss'],['ex','ein **breiter** Flur'],
          ['rel','→ Verbalisierung: verbreitern + AKK = etwas, was zu eng ist, breiter machen']],
   fam=['verbreitern','verengen','die Breite']),
 C(5,'[A:etwas] verbreitern','etwas, was zu eng ist, breiter machen',
   ['Die Stadt will [A:die Straße] vor der Schule **verbreitern**.'],
   gd=0,ge=1,forms=['verbreitern','verbreiterte','hat verbreitert'],fam=['breit','die Verbreiterung','verengen']),
 C(6,'weit','wenn eine Fläche groß ist',
   ['eine **weite** Wüste · ein **weites** Meer · das **weite** Universum'],
   notes=[['ex','eine **weite** Wüste'],['ex','ein **weites** Meer'],['ex','das **weite** Universum'],
          ['rel','→ Verbalisierung: erweitern + AKK = größer machen']],
   fam=['erweitern','die Weite','die Erweiterung']),
 C(7,'[A:etwas] erweitern','größer machen',
   ['Nach dem B2-Kurs möchte ich [A:meinen Wortschatz] noch mehr **erweitern**.'],
   notes=[['rel','Was kann man erweitern? – einen Garten · einen Platz · ein Unternehmen · eine Homepage · das Wissen · den Wortschatz'],
          ['ex','Nach dem B2-Kurs möchte ich [A:meinen Wortschatz] noch mehr **erweitern**.']],
   ge=1,forms=['erweitern','erweiterte','hat erweitert'],fam=['weit','die Erweiterung','vergrößern']),
 C(8,'Verbalisierung von Adjektiven','aus einem Adjektiv ein Verb machen (oft mit ver- / er-)',
   ['lang → **verlängern** · kurz → **verkürzen** · groß → **vergrößern** · klein → **verkleinern**'],
   notes=[['rel','lang → verlängern · kurz → verkürzen'],['rel','groß → vergrößern · klein → verkleinern'],
          ['rel','breit → verbreitern · eng → verengen'],['rel','weit → erweitern · hoch → erhöhen'],
          ['rel','niedrig → erniedrigen (= beleidigen) · tief → vertiefen'],['rel','leicht → erleichtern · schwer → erschweren'],
          ['rel','gut → besser → verbessern · schlecht → verschlechtern (sich)']],
   fam=['verlängern','erhöhen','verbessern']),
 C(9,'[A:etwas] verengen','enger machen',
   ['Der Hass **verengt** [A:das Herz].'],
   forms=['verengen','verengte','hat verengt'],fam=['eng','engstirnig','verbreitern']),
 C(10,'[A:jemanden] erniedrigen','beleidigen; jemanden klein und schlecht fühlen lassen',
   ['Der Chef hat [A:den Praktikanten] vor allen Kollegen **erniedrigt**.'],
   ge=1,forms=['erniedrigen','erniedrigte','hat erniedrigt'],fam=['die Erniedrigung','niedrig','beleidigen']),
 C(11,'[A:etwas] vertiefen','1. etwas physisch tiefer machen · 2. das Wissen tiefer machen',
   ['Das Bauamt ist momentan damit beschäftigt, [A:den Kleinhesseloher See] im Englischen Garten zu **vertiefen**, damit die Besucher wieder Boot fahren können.',
    'Auf der Stufe B2 **werden** [A:unsere Sprachkenntnisse] **vertieft**.'],
   forms=['vertiefen','vertiefte','hat vertieft'],fam=['tief','die Vertiefung','die Tiefe']),
 C(12,'(sich) verschlechtern','schlechter werden / schlechter machen',
   ['Seine Gesundheit **verschlechtert sich** mit zunehmendem Alter.',
    'Da **sich** das Wetter in den letzten Tagen **verschlechtert hat**, müssen wir unsere Wanderung verschieben.'],
   forms=['verschlechtern','verschlechterte','hat verschlechtert'],fam=['schlecht','verbessern','die Verschlechterung']),
 C(13,'engstirnig','wenn jemand ein enges Denken hat und fanatisch ist',
   ['Mit so einem **engstirnigen** Menschen kann man nicht diskutieren.'],
   ge=1,fam=['eng','die Stirn','offen']),
 C(14,'e Werft (-en)','ein Teil eines Hafens, wo Schiffe gebaut werden',
   ['Mein Großvater hat 30 Jahre auf einer **Werft** in Hamburg gearbeitet.'],
   notes=[['rel','→ r Werftarbeiter = jemand, der beim Schiffsbau beschäftigt ist']],
   ge=1,fam=['der Werftarbeiter','der Hafen','das Schiff']),
 C(15,'r Hafen (¨)','ein Ort am Meer, wo die Schiffe kommen und gehen können',
   ['Hamburg hat einen der größten **Häfen** Europas.'],
   notes=[['rel','→ e Hafenstadt']],
   ge=1,fam=['die Hafenstadt','die Werft','das Schiff'])]
lesson=deep({'id':'B2-35','level':'B2','num':35,'date':'10. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-35']
i=next(k for k,l in enumerate(d) if l['id']=='B2-34'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
def norm(s):
    s=re.sub('[-]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
K=[norm(c['front']) for c in lesson['cards']]; print(K)
TR=[('to challenge (sb. to sth.)','викликати (на поєдинок)','προκαλώ','défier, mettre au défi','به مبارزه طلبیدن'),
 ('challenge','виклик','πρόκληση','le défi','چالش'),
 ('game, match (one round)','партія','παρτίδα','la partie','دست (بازی)'),
 ('wide ↔ narrow','широкий ↔ вузький','φαρδύς ↔ στενός','large ↔ étroit','پهن ↔ تنگ'),
 ('to widen','розширювати','διαπλατύνω','élargir','پهن‌تر کردن'),
 ('vast, wide','широкий, неосяжний','απέραντος','vaste','وسیع، پهناور'),
 ('to expand, to extend','розширювати','επεκτείνω','étendre, élargir','گسترش دادن'),
 ('turning adjectives into verbs','утворення дієслів від прикметників','ρήματα από επίθετα','verbes formés sur des adjectifs','ساختن فعل از صفت'),
 ('to narrow','звужувати','στενεύω','rétrécir','تنگ کردن'),
 ('to humiliate','принижувати','ταπεινώνω','humilier','تحقیر کردن'),
 ('to deepen','поглиблювати','βαθαίνω','approfondir','عمیق‌تر کردن'),
 ('to get worse, to worsen','погіршуватися','χειροτερεύω','(se) détériorer','بدتر شدن'),
 ('narrow-minded','обмежений, вузьколобий','στενόμυαλος','borné, étroit d\'esprit','کوته‌فکر، متعصب'),
 ('shipyard','верф','ναυπηγείο','le chantier naval','کارخانهٔ کشتی‌سازی'),
 ('harbour, port','порт, гавань','λιμάνι','le port','بندر')]
for k,t in zip(K,TR):
    for lg,v in zip(['en','uk','el','fr','fa'],t):
        p=f'data/tr/{lg}.json'; j=json.load(open(p)); j[k]=v; json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
ZS=[({'p':'**heraus** + **fordern**','s':'jemanden „herausrufen“ zum Kampf','ex':'jemanden zum Duell herausfordern','fam':'die Herausforderung · fordern'},['provozieren'],[]),
 ({'p':'**herausfordern** → **die Herausforderung**','s':'eine schwere Aufgabe','ex':'eine große Herausforderung','fam':'herausfordern'},['die Schwierigkeit','die Aufgabe'],[]),
 ({'p':'**die Partie**','s':'ein Spiel (Schach, Karten)','ex':'eine Partie Schach','fam':'das Spiel · die Runde'},['das Spiel','die Runde'],[]),
 ({'p':'**breit** ↔ **eng**','s':'viel ↔ wenig Platz zur Seite','ex':'eine enge Gasse','fam':'die Breite · die Enge'},['weit'],['eng','schmal']),
 ({'p':'**ver-** + **breit** + **-ern**','s':'breiter machen','ex':'einen Weg verbreitern','fam':'breit · die Verbreiterung'},['erweitern'],['verengen']),
 ({'p':'**weit** → **die Weite**','s':'groß, offen, ohne Ende','ex':'die weite Welt','fam':'erweitern · die Weite'},['groß','offen'],['eng']),
 ({'p':'**er-** + **weit** + **-ern**','s':'weiter / größer machen','ex':'das Wissen erweitern','fam':'die Erweiterung'},['vergrößern','ausbauen'],['verkleinern','einschränken']),
 ({'p':'**ver-** / **er-** + Adjektiv + **-n**','s':'Adjektiv wird zum Verb','ex':'kurz → verkürzen','fam':'verlängern · erhöhen'},[],[]),
 ({'p':'**ver-** + **eng** + **-en**','s':'enger machen','ex':'Die Straße verengt sich.','fam':'eng · die Verengung'},['einschränken'],['verbreitern','erweitern']),
 ({'p':'**er-** + **niedrig** + **-en**','s':'jemanden „nach unten“ drücken','ex':'sich erniedrigt fühlen','fam':'die Erniedrigung · niedrig'},['demütigen','beleidigen'],['respektieren']),
 ({'p':'**ver-** + **tief** + **-en**','s':'tiefer machen','ex':'sein Wissen vertiefen','fam':'die Vertiefung · tief'},[],[]),
 ({'p':'**ver-** + **schlecht** + **-ern**','s':'schlechter werden','ex':'Die Lage verschlechtert sich.','fam':'die Verschlechterung'},[],['verbessern']),
 ({'p':'**eng** + **die Stirn** + **-ig**','s':'„enge Stirn“ = enges Denken','ex':'engstirnige Ansichten','fam':'die Engstirnigkeit'},['intolerant','borniert'],['offen','tolerant']),
 ({'p':'**die Werft** → **der Werftarbeiter**','s':'Ort für den Schiffsbau','ex':'auf der Werft arbeiten','fam':'der Schiffsbau'},[],[]),
 ({'p':'**der Hafen** → **die Hafenstadt**','s':'Ort für Schiffe','ex':'im Hafen anlegen','fam':'die Hafenstadt · der Hafenarbeiter'},[],[])]
Z=json.load(open('data/zer.json'))
for k,(z,s,a) in zip(K,ZS): conv(z,s,a); Z[k]=z
json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
# Grammatik
G='data/grammatik.json'; g=json.load(open(G)); LL=g if isinstance(g,list) else g['topics']
for t in LL:
    if t['id']=='konj2-verg': t['src']='B2 · Unterricht 28–35'
json.dump(g,open(G,'w'),ensure_ascii=False,separators=(',',':'))
# Schreiben
S='data/schreiben.json'; s=json.load(open(S))
s['email']['src']='B2 · Struktur der Antwort, Unterricht 3–35'
s['email']['models']=[m for m in s['email']['models'] if m['title']!='Konferenzhotel: Zimmerservice und Technik']
s['email']['models'].append({'title':'Konferenzhotel: Zimmerservice und Technik','src':'B2 · Unterricht 35','lines':[
 'An: Spieß','Cc: Kuhn','Betreff: Ihre Beschwerde','','Sehr geehrte Frau Spieß,','',
 'gerade eben habe ich von Ihrer Beschwerde erfahren, dass Sie bei Ihrer Veranstaltung im Oktober Probleme mit unserem Zimmerservice, sowie mit der Technik in unseren Konferenzräumen hatten. Wir verstehen Ihren Ärger und entschuldigen uns aufrichtig.','',
 'Leider kam es bei uns zu organisatorischen Problemen, da wir längere Zeit einen Personalengpass hatten. Inzwischen haben wir allerdings neues Personal eingestellt, so dass wir nicht erwarten, dass in Zukunft solche Pannen wieder vorkommen.','',
 'Ich bedanke mich für Ihr Verständnis und hoffe auf eine Fortsetzung unserer bisher guten Zusammenarbeit. Für weitere Fragen stehe ich Ihnen selbstverständlich gern zur Verfügung.','',
 'Mit freundlichen Grüßen','[Vorname] + [Familienname]']})
pe=[x for x in s['email']['pannen'] if x['id']=='personal'][0]
G1=['Leider kam es bei uns zu organisatorischen Problemen, da wir längere Zeit einen Personalengpass hatten.','Konferenzhotel · U35']
L1=['Inzwischen haben wir allerdings neues Personal eingestellt, so dass wir nicht erwarten, dass in Zukunft solche Pannen wieder vorkommen.','Konferenzhotel · U35']
if G1 not in pe['g']: pe['g'].append(G1)
if L1 not in pe['l2']: pe['l2'].append(L1)
f=s['forum']; f['src']='B2 · Unterricht 16–35'
T=['Interview für die Mitarbeiterzeitung','B2 · Unterricht 35','Alle Mitarbeiterinnen und Mitarbeiter in Ihrer Firma sollen einander besser kennen lernen und sich für die Rubrik „Ganz privat“ in der Mitarbeiterzeitung interviewen lassen. Das Interview kann während der Arbeit stattfinden.']
f['themen']=[x for x in f['themen'] if x[0]!=T[0]]+[T]
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
print('ok')
