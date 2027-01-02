import asyncio,json,re
from base import *
src=open('capall.py').read(); exec(src[src.index('MASK='):src.index('async def main')])
async def main():
    meta={}
    async with async_playwright() as p:
        b,pg=await start(p,430,860,2.4)
        q={"lean":"Coin flip over","read":"the read","r1":"Projects","up":"Role up","start":"lean: starting","l5":"L5","l10":"L10","js":"Julian Strawther","out1":"games without him","last":"Last season at","pct":"OVER 13.5 PTS"}
        async def snap(n,tall):
            await pg.set_viewport_size({"width":430,"height":tall}); await pg.wait_for_timeout(900); await pg.evaluate(NAV); await pg.evaluate(MASK); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"shots/{n}.png"); meta[n]=await pg.evaluate(BOX,q); print(n,meta[n]); await pg.set_viewport_size({"width":430,"height":860}); await pg.wait_for_timeout(500)
        await pg.evaluate(TAB,"props"); await pg.wait_for_timeout(2000); await snap("m_props",1500)
        await pg.get_by_text("Julian Strawther").locator("visible=true").first.click(); await pg.wait_for_timeout(2200)
        await snap("m_card",2000)
        await pg.evaluate("[...document.querySelectorAll('button,summary,div')].filter(e=>/Show the full read/.test(e.textContent)&&e.textContent.length<80).pop()?.click()"); await pg.wait_for_timeout(900)
        await snap("m_read",2400)
        await pg.locator("[role=dialog],.sheet").get_by_text("L5",exact=True).locator("visible=true").first.click(); await pg.wait_for_timeout(1200); await snap("m_win",2400)
        await b.close()
    json.dump(meta,open("shots/meta_m.json","w"))
asyncio.run(main())
