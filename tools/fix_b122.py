import json
P='data/words.json'; d=json.load(open(P))
fix={'B1-22-1':(['Heute stellt man alle Produkte mit Maschinen her.','Man stellt Mercedes in Stuttgart her.'],
                         ['Heute werden alle Produkte von Maschinen hergestellt.','Mercedes wird in Stuttgart hergestellt.'],['die Herstellung','der Hersteller']),
     'B1-22-2':(['Wir erstellen bald den Dienstplan für nächste Woche.','Zwei Experten haben für das Gericht ein medizinisches Gutachten erstellt.'],
                        ['Der Dienstplan für nächste Woche wird bald erstellt.','Ein medizinisches Gutachten wird von zwei Experten für das Gericht erstellt.'],['die Erstellung'])}
for l in d:
  if l['id']!='B1-22': continue
  for c in l['cards']:
    if c['id'] in fix:
      act,pas,fam=fix[c['id']]
      exs=act+['Passiv: '+p for p in pas]
      c['notes']=[n for n in c['notes'] if n[0]!='ex']+[['ex',e] for e in exs]
      c['m']=[[c['def'],exs]]; c['ex']=act[0]; c['family']=fam
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
