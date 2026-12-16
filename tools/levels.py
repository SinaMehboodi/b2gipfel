"""Wortniveau für Karten: A1/A2/B1 aus den offiziellen Goethe/ÖSD-Wortlisten,
sonst Schätzung (B2/C1) über Worthäufigkeit (wordfreq). Schreibt lv + lvg (1 = geschätzt)."""
import json, re, glob, sys
from wordfreq import zipf_frequency as Z
GW = next((a for a in sys.argv[1:] if not a.startswith('--')), '/tmp/gw')
ART = r'^(der|die|das|r|e|s)\s+'
def key(s):
    s = re.sub(r'[-]', '', str(s)).strip()
    s = re.sub(r'\[[ADGR]:([^\]]*)\]', r'\1', s)
    s = re.sub(r'^\((sich[^)]*)\)\s*', '', s)
    s = re.sub(r'^(etwas|jemandem|jemanden|(jdn|jdm|jmdn|jmdm|jmd|etw)\.?)\s*(\((AKK|DAT|A|D)\.?\)\s*)?', '', s.strip(), flags=re.I)
    s = re.split(r'\s*(?:\+|\(|=|,|;|/|↔|→|\|)', s)[0]
    s = re.sub(ART, '', s.strip(), flags=re.I)
    s = re.sub(r'^sich\s+', '', s.strip())
    s = re.sub(r'\(\d+\)$', '', s).strip().lower()
    s = re.sub(r'\s+(an|auf|aus|bei|für|gegen|in|mit|nach|über|um|unter|von|vor|zu|als)$', '', s)
    return s.strip(' .!?…-')
OFF = {}
for lv in ['b1', 'a2', 'a1']:          # niedrigstes Niveau gewinnt
    for f in glob.glob(f'{GW}/{lv}/*.tsv'):
        for line in open(f, encoding='utf-8'):
            w = line.split('\t')[0]
            if w == 'german word': continue
            for part in re.split(r'/', w.split(',')[0]):
                k = key(part)
                if k: OFF[k] = lv.upper()
PREF = ['zurück','zusammen','weiter','heraus','herein','hinaus','voran','vorbei','nach','durch','über','unter','um','an','auf','aus','ab','bei','ein','mit','vor','zu','weg','fest','her','hin','los','ver','be','er','ent','zer','miss','ge']
def known(w): return w in OFF or Z(w, 'de') >= 3.3
def est(k):
    if ' ' in k: return None                  # Wendungen: kein Niveau
    z = Z(k, 'de')
    if z >= 3.0: return 'B2'
    for p in PREF:                             # Präfixverb: Basis bekannt?
        if k.startswith(p) and len(k) - len(p) >= 4 and known(k[len(p):]): return 'B2'
    for i in range(3, len(k) - 3):            # Kompositum: beide Teile bekannt?
        a, b = k[:i], k[i:]
        for a2 in (a, a[:-1] if a.endswith('s') else a):
            if known(a2) and known(b): return 'B2'
    return 'C1'
def level(front):
    k = key(front)
    if not k: return None, 0
    if k in OFF: return OFF[k], 0
    e = est(k); return (e, 1) if e else (None, 0)
if __name__ == '__main__':
    from collections import Counter
    C = Counter(); S = {}
    for P, get in [('data/words.json', lambda d: [c for l in d for c in l['cards']]),
                   ('data/buch.json', lambda d: [c for x in d for c in x['cards']])]:
        d = json.load(open(P))
        for c in get(d):
            lv, g = level(c['front'])
            c.pop('lv', None); c.pop('lvg', None)
            if lv: c['lv'] = lv
            if g: c['lvg'] = 1
            C[(lv, g)] += 1; S.setdefault((lv, g), []).append(c['front'])
        if '--write' in sys.argv: json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(OFF), C)
    import random; random.seed(1)
    for k, v in S.items(): print(k, random.sample(v, min(12, len(v))))
