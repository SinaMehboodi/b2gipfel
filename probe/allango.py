# Temporärer Probelauf: liest NUR die öffentliche Medienliste (Titel, Seite, ID) – keine Audiodateien.
import asyncio, json
from playwright.async_api import async_playwright
URL = 'https://www.allango.net/product/MAXP-607264/aug/978-3-12-607264-9'
async def main():
    out, logs = [], []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width':1280,'height':1600}, locale='de-DE',
              user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36')
        pg = await ctx.new_page()
        async def on_resp(r):
            ct = r.headers.get('content-type','')
            logs.append(f'{r.status} {ct[:30]} {r.url[:200]}')
            if 'json' in ct:
                try:
                    t = await r.text()
                    if 'udio' in t or 'toc' in t: out.append({'url': r.url, 'body': t[:3_000_000]})
                except Exception: pass
        pg.on('response', on_resp)
        try: await pg.goto(URL, wait_until='networkidle', timeout=90000)
        except Exception as e: logs.append('GOTO ' + str(e)[:200])
        await pg.wait_for_timeout(4000)
        for _ in range(60):
            await pg.mouse.wheel(0, 3000); await pg.wait_for_timeout(400)
        await pg.wait_for_timeout(3000)
        dom = await pg.evaluate("""() => ({text: document.body.innerText.slice(0, 200000),
            links: [...document.querySelectorAll('a[href]')].map(a => [a.innerText.trim().slice(0,80), a.href]).filter(x => /toc|audio|id=/.test(x[1])).slice(0, 2000)})""")
        await pg.screenshot(path='probe/shot.png')
        await b.close()
    json.dump({'json': out, 'dom': dom, 'log': logs[:600]}, open('probe/out.json','w'), ensure_ascii=False)
    print(len(out), 'json responses;', len(dom['links']), 'links;', len(logs), 'requests')
asyncio.run(main())
