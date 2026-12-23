import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-44-{i}',**k)
NVV='Nomen-Verb-Verbindung'; ANH='Anhang in der E-Mail'
cards=[
 C(1,'anhängen + DAT + AKK','= einen Text / eine Datei zur E-Mail hinzufügen',
   ['Mit dieser E-Mail **hänge** ich Ihnen meine Schulzeugnisse **an**.'],
   notes=[['ex','Ich **hänge** Ihnen meine Schulzeugnisse **an**.'],['ex','Mit dieser E-Mail **hänge** ich Ihnen meine Schulzeugnisse **an**.'],['rel','als Partizip:'],['ex','(Mit dieser E-Mail) **angehängt** finden Sie meine Schulzeugnisse.']],
   forms=['anhängen','hängte an','hat angehängt'],fam=['r Anhang','beifügen','beilegen'],gd=1,label=ANH),
 C(2,'r Anhang (-hänge)','= Datei, die man an eine E-Mail anhängt',
   ['**Im Anhang** finden Sie meine Schulzeugnisse.'],parent='anhängen + DAT + AKK',fam=['anhängen','e Anlage'],label='Nominalisierung'),
 C(3,'beifügen + DAT + AKK','= einer E-Mail / einem Brief etwas hinzufügen',
   ['Mit dieser E-Mail **füge** ich Ihnen meine Schulzeugnisse **bei**.'],
   notes=[['ex','Ich **füge** Ihnen meine Schulzeugnisse **bei**.'],['ex','Mit dieser E-Mail **füge** ich Ihnen meine Schulzeugnisse **bei**.'],['rel','als Partizip:'],['ex','(Mit dieser E-Mail) **beigefügt** finden Sie meine Schulzeugnisse.']],
   forms=['beifügen','fügte bei','hat beigefügt'],fam=['anhängen','beilegen','e Anlage'],gd=1,label=ANH),
 C(4,'beilegen + DAT + AKK','= einer E-Mail / einem Brief etwas dazulegen',
   ['Mit dieser E-Mail **lege** ich Ihnen meine Schulzeugnisse **bei**.'],
   notes=[['ex','Ich **lege** Ihnen meine Schulzeugnisse **bei**.'],['ex','Mit dieser E-Mail **lege** ich Ihnen meine Schulzeugnisse **bei**.']],
   forms=['beilegen','legte bei','hat beigelegt'],fam=['beiliegen','beifügen','anhängen'],gd=1,label=ANH),
 C(5,'beiliegen','= etwas ist bei einer E-Mail / einem Brief dabei',
   ['Meine Schulzeugnisse **liegen bei**.'],
   notes=[['ex','Meine Schulzeugnisse **liegen bei**.'],['rel','als Partizip:'],['ex','**Beiliegend** finden Sie meine Schulzeugnisse.']],
   forms=['beiliegen','lag bei','hat beigelegen'],fam=['beiliegend','beilegen'],label=ANH),
 C(6,'e Anlage (-n)','= alle Dateien, die man einer E-Mail beigefügt hat',
   ['**In der Anlage** finden Sie meine Schulzeugnisse.'],fam=['r Anhang','beifügen'],label='Nomen'),
 C(7,'ein Angebot machen / unterbreiten','= jemandem etwas anbieten',
   ['Mein Vorgesetzter hat mir **das Angebot unterbreitet**, die Marketingabteilung zu übernehmen.'],
   fam=['anbieten','ein Angebot annehmen'],label=NVV),
 C(8,'etwas in Kauf nehmen','= Schwierigkeiten bei einer Aktion akzeptieren → funktioniert wie obwohl / trotzdem',
   ['Diese Prüfung ist schwer. Viele Kandidaten fallen durch. Aber ich **nehme das Risiko in Kauf**.'],
   fam=['akzeptieren','trotzdem','obwohl'],label=NVV),
 C(9,'Hilfe leisten','= Hilfe anbieten / helfen',
   ['Wenn es auf der Autobahn einen Unfall gibt, müssen die anderen Autofahrer **Hilfe leisten**. Wenn sie das nicht tun, dann machen sie sich strafbar.'],
   fam=['helfen','erste Hilfe leisten'],label=NVV),
 C(10,'ein Bewerbungsgespräch führen','= ein Gespräch mit einem Bewerber / einer Bewerberin haben',
   ['Morgen **führe** ich mein erstes **Bewerbungsgespräch** bei einer Schule in München.'],
   fam=['s Vorstellungsgespräch','ein Gespräch führen'],label=NVV,ge=1)]
lesson=deep({'id':'B2-44','level':'B2','num':44,'date':'23. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-44']
i=next(k for k,l in enumerate(d) if l['id']=='B2-43'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
def norm(s):
    s=re.sub('[\ue000-\ue0ff]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
K=[norm(c['front']) for c in lesson['cards']]
TR=[('to attach (to an e-mail)','прикріпити (до листа)','επισυνάπτω','joindre (à un e-mail)','پیوست کردن (به ایمیل)'),
 ('attachment','вкладення','συνημμένο','pièce jointe','پیوست'),
 ('to enclose, to attach','додати (до листа)','επισυνάπτω, προσθέτω','joindre','ضمیمه کردن'),
 ('to enclose','вкласти (в лист)','εσωκλείω','joindre, inclure','ضمیمه کردن، لای نامه گذاشتن'),
 ('to be enclosed','додаватися (до листа)','επισυνάπτεται','être joint','ضمیمه بودن'),
 ('attachment, enclosure','додаток','συνημμένο, παράρτημα','pièce jointe, annexe','پیوست، ضمیمه'),
 ('to make an offer','зробити пропозицію','κάνω μια προσφορά','faire une offre','پیشنهاد دادن'),
 ('to accept something (as a downside)','змиритися з чимось','δέχομαι κάτι (παρά τις δυσκολίες)','accepter qc (malgré les inconvénients)','چیزی را به جان خریدن، پذیرفتن'),
 ('to give help, to assist','надати допомогу','παρέχω βοήθεια','porter secours, aider','کمک کردن، یاری رساندن'),
 ('to conduct a job interview','проводити співбесіду','διεξάγω συνέντευξη','mener un entretien d’embauche','مصاحبهٔ استخدامی انجام دادن')]
assert len(TR)==len(K)
for li,lg in enumerate(['en','uk','el','fr','fa']):
    p=f'data/tr/{lg}.json'; j=json.load(open(p))
    for k,t in zip(K,TR): j.setdefault(k,t[li])
    json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
ZS=[({'p':'**an** + **hängen**','s':'an etwas dazuhängen','ex':'Ich hänge die Datei an.','fam':'Anhang'},['beifügen','beilegen'],[]),
 ({'p':'**an** + **hängen** → **Anhang**','s':'angehängte Datei','ex':'Siehe Anhang.','fam':'anhängen'},['die Anlage'],[]),
 ({'p':'**bei** + **fügen**','s':'dazugeben','ex':'Ich füge den Lebenslauf bei.','fam':'beigefügt'},['anhängen','beilegen'],[]),
 ({'p':'**bei** + **legen**','s':'dazulegen','ex':'Ich lege die Rechnung bei.','fam':'beiliegen'},['beifügen'],[]),
 ({'p':'**bei** + **liegen**','s':'dabei sein','ex':'Die Unterlagen liegen bei.','fam':'beiliegend'},[],['fehlen']),
 ({'p':'**an** + **legen** → **Anlage**','s':'beigefügte Datei','ex':'In der Anlage finden Sie …','fam':'Anhang'},['der Anhang'],[]),
 ({'p':'**unter** + **breiten**','s':'vorlegen, anbieten','ex':'Er unterbreitet ein Angebot.','fam':'Angebot'},['anbieten','vorschlagen'],['ablehnen']),
 ({'p':'**in Kauf** + **nehmen**','s':'Nachteile akzeptieren','ex':'Ich nehme das in Kauf.','fam':'trotzdem'},['akzeptieren','hinnehmen'],['vermeiden']),
 ({'p':'**Hilfe** + **leisten**','s':'helfen','ex':'Sie leistete sofort Hilfe.','fam':'helfen'},['helfen','unterstützen'],[]),
 ({'p':'**Bewerbung** + **s** + **Gespräch**','s':'Gespräch mit Bewerbern','ex':'Wir führen ein Bewerbungsgespräch.','fam':'Vorstellungsgespräch'},['das Vorstellungsgespräch'],[])]
Z=json.load(open('data/zer.json'))
for k,(z,s,a) in zip(K,ZS):
    if k not in Z: conv(z,s,a); Z[k]=z
json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
S='data/schreiben.json'; s=json.load(open(S))
th=s['forum']['themen']; th[:]=[x for x in th if x[0]!='Firmenhandy für alle']
th.insert(0,['Firmenhandy für alle','B2 · Unterricht 44','Alle Mitarbeitenden sollen ein technisch hochwertiges Firmenhandy bekommen, damit sie auch außerhalb der Arbeitszeit erreichbar sind. Dabei darf man die Handys auch privat nutzen. Die Firma übernimmt die Nutzungsgebühren.'])
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
print(K)
