import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-40-{i}',**k)
NVV='Nomen-Verb-Verbindung'
cards=[
 C(1,'außer Betrieb (sein)','= wenn etwas (eine Maschine / ein Aufzug etc.) kaputt ist und repariert wird',
   ['Diese Woche ist unser Aufzug **außer Betrieb**. Das ist schwer für die Hausbewohner mit Gehbehinderungen.'],
   fam=['in Betrieb','der Betrieb'],label=NVV),
 C(2,'in Betrieb (sein)','= etwas (eine Maschine) funktioniert (wieder)',
   ['Zum Glück ist unser Aufzug Anfang nächster Woche wieder **in Betrieb**. Aber am Wochenende müssen wir leider nach wie vor Treppen steigen.'],
   fam=['außer Betrieb','in Betrieb nehmen'],label=NVV),
 C(3,'[A:den Betrieb] (wieder) aufnehmen','= einen Prozess, eine Maschine wieder funktionieren lassen',
   ['Momentan ist unser Betrieb wegen der Feiertage geschlossen. Nächste Woche **nehmen** wir [A:den Betrieb] **wieder auf**.'],
   forms=['aufnehmen (nimmt auf)','nahm auf','hat aufgenommen'],fam=['die Aufnahme','außer Betrieb','in Betrieb'],label=NVV),
 C(4,'einhalten + AKK (Termin / Vereinbarung / Regel / Gesetz etc.)','= sich an etwas halten, etwas nicht überschreiten',
   ['Wir können [A:den vereinbarten Zeitplan] **einhalten**.','Man kann [A:einen Termin] / [A:eine Geschwindigkeitsbegrenzung] / [A:die Kündigungsfrist] / [A:die Abgabefrist] / [A:die Rückgabefrist] / [A:einen Zeitplan] / [A:eine vertragliche Vereinbarung] **einhalten**.'],
   forms=['einhalten (hält ein)','hielt ein','hat eingehalten'],fam=['die Einhaltung','die Frist'],gd=1),
 C(5,'dennoch = trotzdem','= trotzdem',
   ['Wir haben momentan einen Personalengpass. **Dennoch** können wir den vereinbarten Zeitplan einhalten. Denn wir haben neues Personal eingestellt.',
    '= Wir haben momentan einen Personalengpass. **Trotzdem** können wir den vereinbarten Zeitplan einhalten.'],
   fam=['trotzdem','jedoch']),
 C(6,'betragen','= Angabe von Quantität → Alles, was man messen kann, beträgt etwas',
   ['Die **Höhe** des Gipfels **beträgt** 3000 Meter.','Die **Entfernung** zwischen Klartext und dem Hauptbahnhof **beträgt zwei Kilometer**.','Der Preis der Kaffeemaschine **beträgt 100 Euro**.','Unsere **Pausenzeit beträgt** ca. **20 Minuten**.','Mein Gewicht **beträgt 75 Kilo**.'],
   notes=[['ex','Die **Höhe** des Gipfels **beträgt** 3000 Meter.'],['ex','Die **Entfernung** zwischen Klartext und dem Hauptbahnhof **beträgt zwei Kilometer**.'],['ex','Der Preis der Kaffeemaschine **beträgt 100 Euro**.'],['ex','Unsere **Pausenzeit beträgt** ca. **20 Minuten**.'],['ex','Mein Gewicht **beträgt 75 Kilo**.']],
   forms=['betragen (beträgt)','betrug','hat betragen'],fam=['der Betrag']),
 C(7,'[D:sich] Gedanken über + AKK machen','= über etwas nachdenken, sich Sorgen machen',
   ['Ich **mache** [D:mir] **Gedanken über** [A:meine Prüfung].'],fam=['der Gedanke (-n)','nachdenken über + AKK'],label=NVV,gd=1,ge=1),
 C(8,'in Frage kommen','= möglich sein, eine Option sein',
   ['Für die Stelle **kommen** nur zwei Bewerber **in Frage**.'],fam=['infrage kommen','in Frage stellen'],label=NVV,gd=1,ge=1),
 C(9,'etwas in Kauf nehmen','= einen Nachteil akzeptieren, um etwas zu bekommen',
   ['Für die gute Stelle **nehme** ich den langen Arbeitsweg **in Kauf**.'],fam=['der Kauf','akzeptieren'],label=NVV,gd=1,ge=1)]
lesson=deep({'id':'B2-40','level':'B2','num':40,'date':'17. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-40']
i=next(k for k,l in enumerate(d) if l['id']=='B2-39'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
def norm(s):
    s=re.sub('[\ue000-\ue0ff]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
K=[norm(c['front']) for c in lesson['cards']]
TR=[('out of order, out of service','не працює (несправний)','εκτός λειτουργίας','hors service','از کار افتاده، خارج از سرویس'),
 ('in operation, working','працює, в експлуатації','σε λειτουργία','en service, en marche','در حال کار، فعال'),
 ('to resume operations','відновити роботу','επαναλαμβάνω τη λειτουργία','reprendre l’activité','دوباره شروع به کار کردن'),
 ('to keep, to meet, to comply with (deadline, rule)','дотримуватися (терміну, правила)','τηρώ (προθεσμία, κανόνα)','respecter (un délai, une règle)','رعایت کردن (مهلت، قانون)'),
 ('nevertheless, still','проте, все ж','παρ’ όλα αυτά','néanmoins, pourtant','با این حال'),
 ('to amount to, to be (quantity)','становити (кількість)','ανέρχομαι σε','s’élever à, être de','بالغ شدن بر، بودن (مقدار)'),
 ('to think about, to worry about','замислюватися про, хвилюватися','σκέφτομαι, ανησυχώ για','réfléchir à, s’inquiéter de','به چیزی فکر کردن، نگران بودن'),
 ('to be an option, to come into question','розглядатися як варіант','είναι επιλογή','entrer en ligne de compte','مطرح بودن، گزینه بودن'),
 ('to accept (a disadvantage)','миритися з (недоліком)','αποδέχομαι (ένα μειονέκτημα)','accepter (un inconvénient)','(عیبی را) پذیرفتن، به جان خریدن')]
for li,lg in enumerate(['en','uk','el','fr','fa']):
    p=f'data/tr/{lg}.json'; j=json.load(open(p))
    for k,t in zip(K,TR): j.setdefault(k,t[li])
    json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
ZS=[({'p':'**außer** + **Betrieb**','s':'nicht in Funktion','ex':'Der Automat ist außer Betrieb.','fam':'der Betrieb · in Betrieb'},['kaputt','defekt'],['in Betrieb']),
 ({'p':'**in** + **Betrieb**','s':'in Funktion','ex':'Die Anlage ist wieder in Betrieb.','fam':'in Betrieb nehmen'},['funktionieren'],['außer Betrieb']),
 ({'p':'**Betrieb** + **auf** + **nehmen**','s':'die Arbeit (wieder) beginnen','ex':'Das Werk nimmt den Betrieb auf.','fam':'die Aufnahme'},['starten','wieder öffnen'],['einstellen']),
 ({'p':'**ein** + **halten**','s':'sich daran halten','ex':'eine Frist einhalten','fam':'die Einhaltung'},['beachten','befolgen'],['überschreiten','verletzen']),
 ({'p':'**denn** + **noch**','s':'trotzdem','ex':'Es regnete, dennoch gingen wir spazieren.','fam':'trotzdem'},['trotzdem','jedoch'],[]),
 ({'p':'**be** + **tragen**','s':'eine Menge / Größe haben','ex':'Die Miete beträgt 800 Euro.','fam':'der Betrag'},['ausmachen','sich belaufen auf'],[]),
 ({'p':'**Gedanken** + **machen**','s':'nachdenken, sich sorgen','ex':'Mach dir keine Gedanken!','fam':'der Gedanke · gedanklich'},['nachdenken','sich sorgen'],[]),
 ({'p':'**in** + **Frage** + **kommen**','s':'möglich sein','ex':'Das kommt nicht in Frage!','fam':'die Frage · fraglich'},['möglich sein'],['ausgeschlossen sein']),
 ({'p':'**in** + **Kauf** + **nehmen**','s':'einen Nachteil akzeptieren','ex':'Wartezeiten in Kauf nehmen','fam':'der Kauf'},['akzeptieren','hinnehmen'],['ablehnen'])]
Z=json.load(open('data/zer.json'))
for k,(z,s,a) in zip(K,ZS):
    if k not in Z: conv(z,s,a); Z[k]=z
json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
G='data/grammatik.json'; g=json.load(open(G))
for t in g:
    if t['id']=='werden3': t['src']='B2 · Unterricht 38–40'
json.dump(g,open(G,'w'),ensure_ascii=False,separators=(',',':'))
S='data/schreiben.json'; s=json.load(open(S))
for t in s['forum']['themen']:
    if t[0].startswith('Interview'): t[1]='B2 · Unterricht 35–40'
s['forum']['src']=re.sub(r'Unterricht 16–\d+','Unterricht 16–40',s['forum']['src'])
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
KP='data/kurzvortrag.json'; kv=json.load(open(KP))
for t in kv['topics']:
    if t['id']=='t4': t['src']='B2 · Unterricht 37–40'
json.dump(kv,open(KP,'w'),ensure_ascii=False,separators=(',',':'))
print(K)
