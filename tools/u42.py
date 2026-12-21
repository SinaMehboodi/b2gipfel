import json, re, sys
sys.path.insert(0,'tools')
from lib27 import deep, card
from applysyn import conv
C=lambda i,*a,**k: card(i,*a,cid=f'B2-42-{i}',**k)
AUS='aus- = bis zum Ende'
cards=[
 C(1,'etwas austrinken','= etwas zu Ende trinken',
   ['Peter, **trink** bitte deinen Kakao **aus**. Wir müssen jetzt zum Kindergarten fahren.'],
   forms=['austrinken','trank aus','hat ausgetrunken'],fam=['aufessen','ausschlafen','ausweinen'],label=AUS),
 C(2,'etwas aufessen','= etwas fertig essen',
   ['Bitte spiel nicht mit dem Essen. **Iss** deine Suppe **auf**!','Bitte spiel nicht mit dem Essen. **Iss auf**!'],
   forms=['aufessen (isst auf)','aß auf','hat aufgegessen'],fam=['austrinken','essen']),
 C(3,'ausweinen','= so viel weinen, wie man es braucht',
   ['Lass mich doch **ausweinen**!'],forms=['ausweinen','weinte aus','hat ausgeweint'],fam=['weinen','austrinken','ausschlafen'],label=AUS),
 C(4,'ausschlafen','= so viel schlafen wie nötig',
   ['Unter der Woche **schlafe** ich nie **aus**. Deshalb gehe ich immer müde zur Arbeit.','Heute bin ich leider nicht **ausgeschlafen**. Deshalb sehe ich so müde aus.','Morgen ist ein Feiertag. **Schlaf aus**. Wir können später frühstücken.'],
   notes=[['ex','Unter der Woche **schlafe** ich nie **aus**. Deshalb gehe ich immer müde zur Arbeit.'],['ex','Heute bin ich leider nicht **ausgeschlafen**. Deshalb sehe ich so müde aus.'],['ex','Morgen ist ein Feiertag. **Schlaf aus**. Wir können später frühstücken.']],
   forms=['ausschlafen (schläft aus)','schlief aus','hat ausgeschlafen'],fam=['ausgeschlafen','schlafen'],label=AUS),
 C(5,'es handelt sich bei + DAT um + AKK','= dieser Mensch oder diese Sache ist …',
   ['A. Wer ist Peter? B. **Es handelt sich bei** Peter **um** einen langjährigen Freund von mir.','A. Was ist Klartext? B. **Bei** Klartext **handelt es sich um** eine Münchner Sprachschule.','A. Was ist Netto? B. **Bei** Netto **handelt es sich um** einen sehr beliebten Supermarkt.'],
   notes=[['ex','A. Wer ist Peter? B. **Es handelt sich bei** Peter **um** einen langjährigen Freund von mir.'],['ex','A. Was ist Klartext? B. **Bei** Klartext **handelt es sich um** eine Münchner Sprachschule.'],['ex','A. Was ist Netto? B. **Bei** Netto **handelt es sich um** einen sehr beliebten Supermarkt.']],
   fam=['sich handeln um','es geht um'],gd=1,ge=1),
 C(6,'neulich = vor Kurzem','= vor kurzer Zeit',
   ['Ausdrücke für „vor kurzer Zeit“: **neulich** · neuerlich · jüngst · jüngstens · vor Kurzem · vor kurzer Zeit · in letzter Zeit · **letztens**'],
   notes=[['rel','Ausdrücke für „vor kurzer Zeit“: **neulich** · neuerlich · jüngst · jüngstens · vor Kurzem · vor kurzer Zeit · in letzter Zeit · **letztens**']],
   fam=['letztens','jüngst','in letzter Zeit']),
 C(7,'die Abgänge (Pl.)','= Leute, die eine Firma verlassen haben, die gekündigt haben',
   ['Peter verlässt uns. Er hat einen tollen neuen Job bekommen. Das ist schon der dritte **Abgang** in diesem Jahr.'],
   fam=['der Abgang','die Nachrücker','verlassen'],ge=1),
 C(8,'die Nachrücker (Pl.)','= die Leute, die für die freigewordenen Stellen neu eingestellt wurden',
   ['A. Hast du gehört? Peter verlässt uns. Er hat einen tollen neuen Job bei Amazon bekommen. B. Ach wie schade! Peter ist ein so netter Kollege. Hat man für ihn einen **Nachrücker** gefunden?'],
   fam=['nachrücken','die Abgänge']),
 C(9,'jemanden vormerken','= jemanden in eine Liste für die Zukunft aufnehmen; wenn jemand in eine Warteliste aufgenommen wird',
   ['Guten Tag. Wir erwarten gerade Nachwuchs. Könnten Sie uns für das übernächste Jahr **vormerken**?'],
   forms=['vormerken','merkte vor','hat vorgemerkt'],fam=['sich vormerken lassen','die Warteliste']),
 C(10,'sich vormerken lassen','= wenn jemand mich in eine Liste für die Zukunft aufnehmen soll → Warteliste',
   ['Wir erwarten Nachwuchs und brauchen deshalb einen Kitaplatz in zwei Jahren. Wir **haben** uns bei mehreren Kitas **vormerken lassen**.','Ich will dieses Buch unbedingt und so bald wie möglich. Leider ist es momentan ausgeliehen. Ich **habe** aber das Buch für mich **vormerken lassen**.'],
   fam=['jemanden vormerken','die Warteliste'],gd=1),
 C(11,'nachwachsen','= wachsen, wenn das Alte weg ist',
   ['Die Haare, die Nägel, die Gräser, die Pflanzen in der Natur **wachsen nach**.'],
   forms=['nachwachsen (wächst nach)','wuchs nach','ist nachgewachsen'],fam=['der Nachwuchs','wachsen']),
 C(12,'r Nachwuchs (Sg.)','= ein Baby',
   ['Wir **erwarten** gerade **Nachwuchs**.'],fam=['nachwachsen','das Baby'],label='Nominalisierung'),
 C(13,'umgehend','= sofort',
   ['Frau de Groot ist eine wichtige, langjährige Kundin, die wir auf keinen Fall verlieren wollen. Bitte antworten Sie ihr **umgehend**!','Wir haben in Bayern wieder eine heftige Hochwassersituation. Die bayerische Regierung muss **umgehend Maßnahmen** dagegen **ergreifen**.'],
   fam=['sofort','unverzüglich']),
 C(14,'jemanden einarbeiten = jemanden einweisen','= einem neuen Mitarbeitenden zeigen, wie der Betrieb funktioniert',
   ['Lieber Herr Müller, wir haben bald drei neue Praktikant:innen in unserem Betrieb. Hätten Sie nächste Woche Zeit, sie **einzuarbeiten**?'],
   forms=['einarbeiten','arbeitete ein','hat eingearbeitet'],fam=['die Einarbeitung','einweisen']),
 C(15,'einerseits … andererseits','= Aufzählung von Gegensätzen oder von zwei Faktoren',
   ['**Einerseits** … **andererseits** · **zum einen** … **zum anderen** · **erstens** … **zweitens**'],
   notes=[['rel','**Einerseits** … **andererseits** · **zum einen** … **zum anderen** · **erstens** … **zweitens**']],
   fam=['zum einen … zum anderen','erstens … zweitens']),
 C(16,'e Vorgabe (-n)','= Regeln für die Durchführung von einer Aufgabe',
   ['Es gibt bei der B2-Prüfung die **Vorgabe**, dass man nur mit Bleistift schreibt.','Bitte beachten Sie bei der Prüfung die konkreten **Vorgaben** von telc.','Unser Lehrer **macht keine Vorgaben dazu**, wann und wie man die Hausaufgaben machen soll. Das ist jedem freigestellt.'],
   notes=[['ex','Es gibt bei der B2-Prüfung die **Vorgabe**, dass man nur mit Bleistift schreibt.'],['ex','Bitte beachten Sie bei der Prüfung die konkreten **Vorgaben** von telc.'],['rel','eine Vorgabe machen + zu + DAT'],['ex','Unser Lehrer **macht keine Vorgaben dazu**, wann und wie man die Hausaufgaben machen soll. Das ist jedem freigestellt.']],
   fam=['vorgeben','eine Vorgabe machen zu + DAT']),
 C(17,'r Zuspruch (Sg.)','= Zustimmung / Ermutigung',
   ['Erfahrene Lehrer:innen wissen, dass Kinder nicht nur Kritik, sondern auch **Zuspruch** brauchen.','Mein Vorschlag, dass wir jedes Jahr mehrtägige Betriebsausflüge machen, **fand großen Zuspruch** auf unserer letzten Sitzung.'],
   notes=[['ex','Erfahrene Lehrer:innen wissen, dass Kinder nicht nur Kritik, sondern auch **Zuspruch** brauchen.'],['rel','Zuspruch finden = wenn etwas von einem Publikum akzeptiert wird'],['ex','Mein Vorschlag, dass wir jedes Jahr mehrtägige Betriebsausflüge machen, **fand großen Zuspruch** auf unserer letzten Sitzung.']],
   fam=['Zuspruch finden','die Ermutigung','die Zustimmung']),
 C(18,'Jemand liegt falsch.','= jemand hat eine falsche Erklärung für etwas',
   ['A. Sag mal, Peter, hast du nicht diesen Mittwoch Geburtstag? B. Leider **liegst du da falsch**. Ich habe erst nächsten Mittwoch Geburtstag.','A. Bonn ist die Hauptstadt von Deutschland. B. Entschuldigung, **Sie liegen da falsch**. Nicht Bonn, sondern Berlin ist die Hauptstadt Deutschlands.'],
   sec='Idiomatische Sätze',fam=['sich irren','richtig liegen'])]
lesson=deep({'id':'B2-42','level':'B2','num':42,'date':'21. Dezember 2026','cards':cards})
P='data/words.json'; d=json.load(open(P)); d=[l for l in d if l['id']!='B2-42']
i=next(k for k,l in enumerate(d) if l['id']=='B2-40'); d.insert(i,lesson)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
def norm(s):
    s=re.sub('[\ue000-\ue0ff]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
K=[norm(c['front']) for c in lesson['cards']]
TR=[('to drink up','випити до дна','πίνω μέχρι τέλους','finir de boire','تا ته نوشیدن'),
 ('to eat up','доїсти','τρώω όλο','finir de manger','تا ته خوردن'),
 ('to have a good cry','виплакатися','κλαίω όσο χρειάζεται','pleurer tout son soûl','حسابی گریه کردن، دل سیر گریه کردن'),
 ('to sleep in, to get enough sleep','виспатися','χορταίνω ύπνο','faire la grasse matinée, dormir son content','خوب خوابیدن، خستگی در کردن با خواب'),
 ('X is (a) …, we are dealing with …','йдеться про …, це …','πρόκειται για …','il s’agit de …','… یک … است، موضوع … است'),
 ('recently, the other day','нещодавно','πρόσφατα, τις προάλλες','récemment, l’autre jour','اخیراً، چند وقت پیش'),
 ('departures, leavers (staff)','звільнені, ті, хто пішов','αποχωρήσεις (προσωπικού)','départs (du personnel)','کسانی که شرکت را ترک کرده‌اند'),
 ('successors, replacements','наступники, нові працівники','αντικαταστάτες','remplaçants','جایگزین‌ها، نیروهای جدید'),
 ('to put someone on a waiting list','записати когось у список очікування','βάζω κάποιον σε λίστα αναμονής','inscrire qn sur une liste d’attente','کسی را در لیست انتظار ثبت کردن'),
 ('to put one’s name down, to reserve','записатися (в чергу), зарезервувати','γράφομαι σε λίστα, κάνω κράτηση','se faire inscrire, réserver','خود را در لیست انتظار ثبت کردن، رزرو کردن'),
 ('to grow back','відростати','ξαναφυτρώνω','repousser','دوباره رشد کردن'),
 ('offspring, a baby (on the way)','поповнення в сім’ї, дитина','απόγονος, μωρό','progéniture, un bébé','بچه، فرزند (در راه)'),
 ('immediately, promptly','негайно','αμέσως','immédiatement, sans délai','فوراً، بی‌درنگ'),
 ('to train someone in, to onboard','вводити в курс справи','εκπαιδεύω (νέο υπάλληλο)','former, mettre au courant','آموزش دادن به همکار تازه‌وارد'),
 ('on the one hand … on the other hand','з одного боку … з іншого боку','αφενός … αφετέρου','d’une part … d’autre part','از یک طرف … از طرف دیگر'),
 ('requirement, guideline','вимога, установка','προδιαγραφή, οδηγία','consigne, directive','دستورالعمل، الزام'),
 ('encouragement, approval','підтримка, схвалення','ενθάρρυνση, επιδοκιμασία','encouragement, approbation','تشویق، استقبال'),
 ('someone is wrong','хтось помиляється','κάποιος κάνει λάθος','quelqu’un se trompe','کسی اشتباه می‌کند')]
assert len(TR)==len(K)
for li,lg in enumerate(['en','uk','el','fr','fa']):
    p=f'data/tr/{lg}.json'; j=json.load(open(p))
    for k,t in zip(K,TR): j.setdefault(k,t[li])
    json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
ZS=[({'p':'**aus** + **trinken**','s':'bis zum Ende trinken','ex':'Trink deinen Tee aus!','fam':'trinken · aufessen'},['leeren'],[]),
 ({'p':'**auf** + **essen**','s':'alles essen','ex':'Iss deinen Teller auf!','fam':'essen · austrinken'},['verputzen'],['übrig lassen']),
 ({'p':'**aus** + **weinen**','s':'zu Ende weinen','ex':'Sie hat sich bei mir ausgeweint.','fam':'weinen'},[],[]),
 ({'p':'**aus** + **schlafen**','s':'genug schlafen','ex':'Am Sonntag schlafe ich aus.','fam':'ausgeschlafen · schlafen'},[],['übermüdet sein']),
 ({'p':'**sich** + **handeln** + **um**','s':'etwas ist …','ex':'Es handelt sich um einen Fehler.','fam':'es geht um'},['es geht um'],[]),
 ({'p':'**neu** + **-lich**','s':'vor kurzer Zeit','ex':'Neulich habe ich ihn getroffen.','fam':'letztens · jüngst'},['letztens','vor Kurzem','kürzlich'],[]),
 ({'p':'**ab** + **gehen** → **Abgang**','s':'Weggang aus der Firma','ex':'Es gab viele Abgänge.','fam':'abgehen'},['der Weggang'],['der Zugang']),
 ({'p':'**nach** + **rücken** + **-er**','s':'wer die freie Stelle bekommt','ex':'Wer ist der Nachrücker?','fam':'nachrücken'},['der Nachfolger'],[]),
 ({'p':'**vor** + **merken**','s':'für später notieren','ex':'Ich merke Sie für März vor.','fam':'die Vormerkung'},['reservieren','notieren'],['streichen']),
 ({'p':'**vor** + **merken** + **lassen**','s':'sich auf eine Liste setzen lassen','ex':'Ich lasse mich vormerken.','fam':'die Vormerkung'},['reservieren'],[]),
 ({'p':'**nach** + **wachsen**','s':'wieder wachsen','ex':'Die Haare wachsen nach.','fam':'der Nachwuchs'},[],[]),
 ({'p':'**nach** + **Wuchs**','s':'Kinder, neue Generation','ex':'Die Firma sucht Nachwuchs.','fam':'nachwachsen'},['das Baby','die Kinder'],[]),
 ({'p':'**um** + **gehen** + **-d**','s':'sofort','ex':'Antworten Sie umgehend.','fam':'sofort'},['sofort','unverzüglich'],['später']),
 ({'p':'**ein** + **arbeiten**','s':'jemandem die Arbeit zeigen','ex':'Wer arbeitet die Neue ein?','fam':'die Einarbeitung'},['einweisen','anlernen'],[]),
 ({'p':'**einer** + **-seits** / **anderer** + **-seits**','s':'von der einen Seite … von der anderen Seite','ex':'Einerseits teuer, andererseits gut.','fam':'zum einen … zum anderen'},['zum einen … zum anderen'],[]),
 ({'p':'**vor** + **geben** → **Vorgabe**','s':'Regel für eine Aufgabe','ex':'Halten Sie sich an die Vorgaben.','fam':'vorgeben'},['die Regel','die Richtlinie'],[]),
 ({'p':'**zu** + **sprechen** → **Zuspruch**','s':'Ermutigung, Zustimmung','ex':'Der Vorschlag fand Zuspruch.','fam':'zusprechen'},['die Ermutigung','die Zustimmung'],['die Ablehnung','die Kritik']),
 ({'p':'**falsch** + **liegen**','s':'sich irren','ex':'Da liegst du falsch.','fam':'richtig liegen'},['sich irren'],['richtig liegen','recht haben'])]
Z=json.load(open('data/zer.json'))
for k,(z,s,a) in zip(K,ZS):
    if k not in Z: conv(z,s,a); Z[k]=z
json.dump(Z,open('data/zer.json','w'),ensure_ascii=False,separators=(',',':'))
# Forum-Modelltext „Interview“ (im Protokoll als Kurzvortrag 4 bezeichnet)
Y,E,B,BE='\ue004','\ue000','\ue005','\ue006'
S='data/schreiben.json'; s=json.load(open(S))
s['forum']['models']=[m for m in s['forum']['models'] if m.get('title')!='Interview für die Mitarbeiterzeitung']
s['forum']['models'].insert(0,{'title':'Interview für die Mitarbeiterzeitung','src':'B2 · Unterricht 42','short':'Interview','lines':[
 'Hallo zusammen!','',
 f'{Y}Habt ihr gehört, dass alle Mitarbeitenden für unsere Mitarbeiterzeitung Interviews geben sollen?{E} Die Interviews sollen in der Arbeitszeit stattfinden. Ich möchte im Folgenden einige Vor- und Nachteile dieser Idee aufzählen.','',
 f'Für die Idee spricht {Y}{B}erstens{BE}{E}, dass sich damit das Betriebsklima verbessern kann. Denn die Kolleginnen und Kollegen lernen sich durch die Interviews besser kennen. Da die Interviews in der Arbeitszeit stattfinden, verlieren wir {Y}{B}zweitens{BE}{E} keine Freizeit. {Y}{B}Drittens{BE}{E} können die Interviews die Motivation für die Zusammenarbeit der Kolleg*innen fördern. Damit könnte man die Arbeitsleistung noch steigern.','',
 f'Gegen die Idee spricht allerdings, dass einige Mitarbeitende wahrscheinlich {Y}{B}Probleme damit haben,{BE}{E} in den Interviews über ihr Privatleben {Y}{B}zu sprechen{BE}{E}.','',
 f'Da aber {Y}{B}m. E.{BE}{E} die Vorteile überwiegen, {Y}{B}unterstütze ich den Vorschlag gern{BE}{E}.']})
json.dump(s,open(S,'w'),ensure_ascii=False,separators=(',',':'))
print(K)
