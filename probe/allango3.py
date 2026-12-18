# Temporärer Probelauf 3: prüft nur, ob die öffentliche Audio-Adresse von einer fremden Seite aus abspielbar ist. Nichts wird gespeichert.
import asyncio, json, subprocess, threading, http.server, socketserver, os
B = 'https://www.allango.net/eksd/repo/public/607264/sf455-32132'
U = B + '-aac-hev2-2ch-56kbps.cmfa'
res = {'curl': {}}
for name, extra in [('plain', []), ('ref_github', ['-H','Referer: https://sinamehboodi.github.io/b2gipfel/','-H','Origin: https://sinamehboodi.github.io'])]:
    for u in [U, B + '.mp3', B + '-mpeg-dash-playlist.mpd']:
        r = subprocess.run(['curl','-s','-o','/dev/null','-D','-','-r','0-99',*extra,u], capture_output=True, text=True, timeout=60)
        res['curl'][name + ' ' + u.rsplit('/',1)[1]] = r.stdout[:700]
html = f'''<!doctype html><audio id=a1 preload=auto referrerpolicy="no-referrer" src="{U}"></audio><audio id=a2 preload=auto src="{U}"></audio>'''
os.makedirs('/tmp/t', exist_ok=True); open('/tmp/t/index.html','w').write(html)
os.chdir('/tmp/t')
srv = socketserver.TCPServer(('127.0.0.1', 8899), http.server.SimpleHTTPRequestHandler); threading.Thread(target=srv.serve_forever, daemon=True).start()
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        for eng in ['chromium', 'webkit']:
            try:
                b = await getattr(p, eng).launch(args=['--autoplay-policy=no-user-gesture-required'] if eng=='chromium' else [])
                pg = await b.new_page(); await pg.goto('http://127.0.0.1:8899/'); await pg.wait_for_timeout(6000)
                r = await pg.evaluate("""async () => { const o = {}; for (const id of ['a1','a2']) { const a = document.getElementById(id); a.muted = true;
                    let err = a.error ? a.error.code : null; try { await a.play(); } catch(e) { err = String(e); }
                    await new Promise(r => setTimeout(r, 2500)); o[id] = {ready: a.readyState, dur: a.duration, t: a.currentTime, err: a.error ? a.error.code : err, mime: a.canPlayType('audio/mp4; codecs="mp4a.40.29"')}; a.pause(); } return o; }""")
                res[eng] = r; await b.close()
            except Exception as e: res[eng] = str(e)[:300]
asyncio.run(main())
json.dump(res, open(os.path.expanduser('~/work_out3.json'),'w'), indent=1)
print(json.dumps(res, indent=1)[:3000])
