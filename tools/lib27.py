import json, re
def M(s):
    s = re.sub(r'\[A:(.*?)\]', '\\1', s)
    s = re.sub(r'\[D:(.*?)\]', '\\1', s)
    s = re.sub(r'\[G:(.*?)\]', '\\1', s)
    s = re.sub(r'\[R:(.*?)\]', '\\1', s)
    s = re.sub(r'\*\*(.+?)\*\*', '\\1', s)
    return s
def deep(o):
    if isinstance(o, str): return M(o)
    if isinstance(o, list): return [deep(x) for x in o]
    if isinstance(o, dict): return {k: deep(v) for k, v in o.items()}
    return o

def card(i, front, d, exs, sec='Wörter', notes=None, forms=None, fam=None, parent=None, label=None, gd=0, ge=0, cid=None):
    c = {'id': cid or f'B2-27-{i}', 'section': sec, 'group': '', 'front': front, 'def': d,
         'notes': notes if notes is not None else [['ex', e] for e in exs],
         'family': fam or [], 'ex': exs[0] if exs else '', 'forms': forms}
    if label is not None: c['label'] = label
    if parent: c['parent'] = parent; c.pop('notes')
    if gd: c['gd'] = 1
    if ge: c['ge'] = 1
    if exs and len(exs) > 1 and not parent: c['m'] = [[d, exs[:2]]]
    return c

