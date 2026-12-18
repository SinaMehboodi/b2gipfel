# Temporärer Probelauf 2: findet nur die ADRESSE, über die allango ein Audio abspielt. Es wird keine Audiodatei gespeichert.
import asyncio, json, subprocess
from playwright.async_api import async_playwright
URL = 'https://www.allango.net/product/MAXP-607264/aug/978-3-12-607264-9?shhh=true&type=audio&id=978-3-12-607264-9%2F32132toc40999'
async def main():
    media, logs = [], []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width':1280,'height':1000}, locale='de-DE',
              user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36')
        pg = await ctx.new_page()
        def on_req(r):
            u = r.url
            if any(x in u.lower() for x in ['.mp3','audio','media','asset','stream','sf455']) and not u.endswith('.js'):
                media.append({'url': u, 'type': r.resource_type, 'headers': {k:v for k,v in r.headers.items() if k.lower() in ('authorization','cookie','referer','range')}})
        async def on_resp(r):
            u = r.url
            if any(x in u.lower() for x in ['.mp3','sf455','/asset','media']):
                h = await r.all_headers()
                logs.append({'url': u, 'status': r.status, 'ct': h.get('content-type'), 'acao': h.get('access-control-allow-origin'), 'ar': h.get('accept-ranges'), 'cl': h.get('content-length')})
        pg.on('request', on_req); pg.on('response', on_resp)
        try: await pg.goto(URL, wait_until='networkidle', timeout=90000)
        except Exception as e: logs.append({'goto': str(e)[:200]})
        await pg.wait_for_timeout(5000)
        for sel in ['button[aria-label*="Play" i]','button[aria-label*="Abspielen" i]','button[title*="Play" i]','audio','.vjs-play-control','[class*="play" i]']:
            try:
                el = pg.locator(sel).first
                if await el.count():
                    if sel=='audio': await pg.evaluate("document.querySelector('audio') && document.querySelector('audio').play()")
                    else: await el.click(timeout=3000)
                    logs.append({'clicked': sel}); await pg.wait_for_timeout(4000)
            except Exception as e: logs.append({'err': sel, 'e': str(e)[:120]})
        srcs = await pg.evaluate("[...document.querySelectorAll('audio,video,source')].map(e=>e.currentSrc||e.src)")
        await pg.screenshot(path='probe/shot2.png')
        await b.close()
    test = []
    cand = [m['url'] for m in media if '.mp3' in m['url'].lower()] + [s for s in srcs if s and s.startswith('http')]
    for u in list(dict.fromkeys(cand))[:3]:
        r = subprocess.run(['curl','-s','-o','/dev/null','-D','-','-r','0-1023','-H','Origin: https://sinamehboodi.github.io', u], capture_output=True, text=True, timeout=60)
        test.append({'url': u, 'headers_without_cookies': r.stdout[:1500]})
    json.dump({'media_requests': media[:80], 'media_responses': logs[:80], 'element_srcs': srcs, 'curl_test': test}, open('probe/out2.json','w'), ensure_ascii=False, indent=1)
    print(len(media), 'media requests;', srcs)
asyncio.run(main())
