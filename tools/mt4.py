import json, re, sys
sys.path.insert(0,'tools')
from applysyn import conv
def mk(s):
    for a,b in (('A','\ue001'),('D','\ue002'),('G','\ue003')): s=re.sub(r'\['+a+r':(.*?)\]', b+r'\1'+'\ue000', s)
    return re.sub(r'\*\*(.+?)\*\*', '\ue005'+r'\1'+'\ue006', s)
from mt4ext import EXT
parts={}; cur=None
for ln in open('tools/mt4data.txt',encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    if ln.startswith('# '):
        pid,title=ln[2:].split('|'); parts[pid]={'id':pid,'title':title,'words':[]}; cur=parts[pid]; continue
    f=ln.split('|'); front,d,ex,forms,lv,ext,p,s,zex,fam,syn,ant,*tr=f
    sp=lambda x:[y.strip() for y in x.split(';') if y.strip() and y.strip()!='—']
    w={'front':mk(front),'def':mk(d),'ex':mk(ex),'forms':forms.split('~') if forms else None,'lv':lv,'ext':mk(EXT.get(front) or ext)}
    z={'p':p,'s':s,'ex':zex,'fam':' · '.join(sp(fam))}; conv(z,sp(syn),sp(ant)); w['zer']=z
    w['_tr']=dict(zip(['en','uk','el','fr','fa'],tr)); cur['words'].append(w)
P=lambda *ids:[parts[i] for i in ids]
secs=[{'id':'lesen','title':'Lesen','emo':'📖','parts':P('l1','l2','l3','l4')},
 {'id':'hoeren','title':'Hören','emo':'🎧','parts':P('h1','h2','h3','h4')},
 {'id':'hs','title':'Hören und Schreiben','emo':'📞','parts':P('hs')},
 {'id':'sprach','title':'Sprachbausteine','emo':'🧩','parts':P('s1','s2')}]
def norm(s):
    s=re.sub('[-]','',s).lower(); s=re.sub(r'\s+',' ',s).strip(); return s.rstrip('.,;:!?').strip()
TR={lg:json.load(open(f'data/tr/{lg}.json')) for lg in ['en','uk','el','fr','fa']}
for s in secs:
    for p in s['parts']:
        for i,w in enumerate(p['words']):
            w['id']=f"mt4-{p['id']}-{i+1}"
            for lg,v in w.pop('_tr').items(): TR[lg].setdefault(norm(w['front']),v)
for lg,t in TR.items(): json.dump(t,open(f'data/tr/{lg}.json','w'),ensure_ascii=False,separators=(',',':'))
SOLVE={
 's1':{'title':'Lösungen & Erklärungen','tip':[
   'Lies zuerst den ganzen Brief: Eine Bewerberin hat noch keine Antwort bekommen und fragt nach dem Termin für das Vorstellungsgespräch.',
   'Wortstellung prüfen: Verb am Satzende → Nebensatz-Wort (da, wenn, wann, ob). Verb auf Position 2 → Adverb (bisher, daher).',
   'Indirekte Fragen: „wissen, **wann** …“ (Zeit) – „wissen, **ob** …“ (Ja/Nein-Frage).',
   'Jedes Wort nur einmal. Vier Wörter bleiben übrig.'],
  'gaps':[
   ['46','Kurz ___ hatte ich eine Bestätigung … erhalten','e','DARAUF','„kurz **darauf**“ = kurze Zeit danach (nach der Bewerbung). Feste Verbindung.','**seit** braucht ein Nomen oder einen Nebensatz; **sobald** leitet einen Nebensatz ein (Verb am Ende).'],
   ['47','Eine weitere Rückmeldung habe ich ___ nicht bekommen','b','BISHER','„**bisher** nicht“ = bis jetzt nicht. Passt zum Perfekt (habe … bekommen).','**seit** ist eine Präposition / ein Nebensatz-Wort; **daher** (Folge) passt nicht zum Inhalt.'],
   ['48','___ ich an der Stelle außerordentlich interessiert bin, würde ich mich … freuen','c','DA','Nebensatz mit Grund (Verb **bin** am Ende), danach der Hauptsatz mit Verb zuerst (würde). **da** = weil.','**daher** steht mit Verb auf Position 2 (kein Nebensatz); **aufgrund** braucht ein Nomen im Genitiv.'],
   ['49','___ Sie schon wissen, …, wäre ich für eine kurze Information dankbar','j','WENN','Bedingung: „**Wenn** Sie schon wissen …, wäre ich dankbar.“ Danach Konjunktiv II (wäre).','**ob** und **wann** sind Fragewörter für indirekte Fragen – hier ist aber eine Bedingung gemeint.'],
   ['50','… wissen, ___ die Vorstellungsgespräche in etwa stattfinden werden','i','WANN','Indirekte Frage nach der **Zeit**: Wann finden die Gespräche statt? „in etwa“ = ungefähr (Datum).','**ob** fragt nur Ja/Nein; **sobald** leitet keine indirekte Frage ein.'],
   ['51','… würde gern wissen, ___ ich diese wie geplant antreten kann','f','OB','Indirekte Ja/Nein-Frage: Kann ich die Reise antreten – ja oder nein? → **ob**.','**wann** ist schon bei 50 benutzt und passt nicht zur Ja/Nein-Frage.']],
  'rest':'Nicht benutzt: a AUFGRUND · d DAHER · g SEIT · h SOBALD'},
 's2':{'title':'Lösungen & Erklärungen','tip':[
   'Ein **Angebot** einer Firma an einen Kunden: Danke für die Anfrage → Preise → Lieferung und Zahlung → Zusatzangebot → Schluss.',
   'Typische Geschäftsbrief-Wendungen: „Die Lieferzeit **beträgt** …“, „zahlbar **ohne Abzug**“, „Ich stehe Ihnen **zur Verfügung**.“',
   'Lies den Satz nach der Lücke: „um höchste Stabilität … zu gewährleisten“ erklärt, dass es um das Material geht.'],
  'gaps':[
   ['52','wir danken Ihnen für ___ vom 15.07.','b','Ihre Anfrage','Der Kunde hat zuerst **angefragt**, die Firma antwortet mit einem Angebot.','**Ihre Ankunft** passt nicht zu einem Geschäftsbrief; **Ihr Anschreiben** ist zu allgemein und nicht die feste Formel.'],
   ['53','___ ca. 2 Wochen, nachdem der Auftrag erteilt wurde','b','Die Lieferzeit beträgt','„Die Lieferzeit **beträgt** ca. 2 Wochen“ – es geht um die Zeit bis zur Lieferung.','„Das Angebot umfasst“ und „Die Lieferung enthält“ passen nicht zu einer Zeitangabe.'],
   ['54','dass der Kaufpreis innerhalb von 30 Tagen nach Rechnungsdatum ___','c','ohne Abzug fällig ist','Feste Formel: Der Betrag ist **ohne Abzug** (ohne Skonto) **fällig** = muss komplett bezahlt werden.','„mit Kosten verbunden“ und „mit Zinsen höher“ passen nicht zur Frist von 30 Tagen.'],
   ['55','ist aus ___ hergestellt, um höchste Stabilität und Langlebigkeit zu gewährleisten','a','hochwertigem Material','Stabilität und Langlebigkeit hängen vom **Material** ab. „aus + DAT“ → hochwertig**em** Material.','Design und Technik erklären keine Stabilität; man stellt etwas „aus Material“ her, nicht „aus Design“.'],
   ['56','Wir würden uns sehr freuen, wenn unser Angebot ___','b','Ihre Zustimmung findet','„Zustimmung finden“ = dem Kunden gefällt das Angebot, er sagt Ja.','„bald geliefert wird“ – ein Angebot wird nicht geliefert; „zur Diskussion steht“ passt nicht zu „sich freuen“.'],
   ['57','Für Fragen stehe ich Ihnen jederzeit ___','c','zur Verfügung','Feste Schlussformel: „Für Fragen stehe ich Ihnen **zur Verfügung**.“','„zum Telefongespräch“ / „zur Beratung stehen“ sind keine festen Formeln.']]}}
B=lambda x: re.sub(r'\*\*(.*?)\*\*','\\1',x) if isinstance(x,str) else [B(y) for y in x]
for s in secs:
    for p in s['parts']:
        if p['id'] in SOLVE: p['solve']={k:B(v) for k,v in SOLVE[p['id']].items()}
test={'id':'m4','title':'Modelltest 4','sub':'Wortschatz','sections':secs}
PP='data/modelltests.json'; D=json.load(open(PP))
D['tests']=[t for t in D['tests'] if t['id']!='m4']+[test]
json.dump(D,open(PP,'w'),ensure_ascii=False,separators=(',',':'))
print({p['id']:len(p['words']) for s in secs for p in s['parts']}, sum(len(p['words']) for s in secs for p in s['parts']))
