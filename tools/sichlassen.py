import json, sys
sys.path.insert(0,'tools')
from lib27 import deep
G='data/grammatik.json'; g=json.load(open(G)); t=[x for x in g if x['id']=='wb-lassen'][0]
t['sub']='lassen + Infinitiv · gelassen · sich lassen'
rows=t['blocks'][0]['rows']
rows[:]=[r for r in rows if not r[0].startswith('5')]
rows.append(deep(['5 · sich lassen + Infinitiv (= man kann)','Dieser Text **lässt sich** ohne Wörterbuch nicht **verstehen**.','Dieser Text **hat sich** ohne Wörterbuch nicht **verstehen lassen**.']))
t['blocks']=[b for b in t['blocks'] if not (b['type']=='rules' and b['items'] and b['items'][0][0].startswith('sich lassen'))]
t['blocks'].append(deep({'type':'rules','items':[
 ['sich lassen + Infinitiv = man kann','Das Subjekt ist die Sache, nicht die Person. Die Bedeutung ist passiv: Man kann etwas mit der Sache machen.',
  ['Dieser Text **lässt sich** ohne Wörterbuch nicht **verstehen**.','= **Man kann** diesen Text ohne Wörterbuch nicht **verstehen**.','= Dieser Text **kann** ohne Wörterbuch nicht **verstanden werden**.']],
 ['Oft mit leicht / gut / schwer / kaum / nicht','Das Adverb sagt, wie einfach es ist.',
  ['Eine gute Bäckerei **lässt sich** in der Augustenstraße **leicht finden**.','= Man kann in der Augustenstraße leicht eine gute Bäckerei finden.','Das Kino **lässt sich** ohne Internet nicht **finden**.','Das Problem **lässt sich** schnell **lösen**.']],
 ['Gleiche Bedeutung: Adjektiv auf -bar / -lich','sich (nicht) … lassen = (nicht) …bar',
  ['Der Text lässt sich nicht verstehen. = Der Text ist nicht **verständlich**.','Das Problem lässt sich lösen. = Das Problem ist **lösbar**.','Der Fehler lässt sich vermeiden. = Der Fehler ist **vermeidbar**.']],
 ['Vergangenheit','Meist Präteritum: ließ sich + Infinitiv. Perfekt (hat sich … + Infinitiv + lassen) ist möglich, aber schwerer.',
  ['Das Kino **ließ sich** ohne Internet nicht **finden**.','Das Kino **hat sich** ohne Internet nicht **finden lassen**.']],
 ['Achtung: ohne sich = etwas machen lassen','lassen + Infinitiv ohne sich: Jemand anderes macht es für mich (Bedeutung 1–3).',
  ['Ich **lasse** mir die Haare **schneiden**. (= Der Friseur schneidet sie.)','Der Text **lässt sich** gut **lesen**. (= Man kann ihn gut lesen.)']]]}))
t['drill']=[d for d in t['drill'] if not d[2].startswith('sich lassen')]
t['drill']+= [
 ['Dieser Text ___ sich ohne Wörterbuch nicht verstehen.','lässt','sich lassen · Präsens, er/sie/es'],
 ['Diese Fragen ___ sich leicht beantworten.','lassen','sich lassen · Präsens, Plural'],
 ['Das Problem lässt sich schnell ___. (lösen)','lösen','sich lassen · Infinitiv am Ende'],
 ['Man kann das Fenster nicht öffnen. = Das Fenster lässt sich nicht ___.','öffnen','sich lassen · = man kann'],
 ['Gestern ___ sich das Kino ohne Internet nicht finden.','ließ','sich lassen · Präteritum'],
 ['Der Fehler lässt sich vermeiden. = Der Fehler ist ___.','vermeidbar','sich lassen · = -bar']]
json.dump(g,open(G,'w'),ensure_ascii=False,separators=(',',':'))
print(len(t['drill']))
