import asyncio,json
from base import *
src=open('capall.py').read(); exec(src[src.index('MASK='):src.index('async def main')])
BLUR="""()=>{for(const e of document.querySelectorAll('body *')){if(e.children.length<14&&/RECORD/i.test(e.textContent)&&/HEAT CHECK SEASON|Last 10 nights/i.test(e.textContent)&&e.offsetWidth>150&&e.offsetWidth<600){for(const c of e.querySelectorAll('*')){if(!c.children.length&&/[0-9]/.test(c.textContent)&&!/^0?5$/.test(c.textContent.trim()))c.style.filter='blur(11px)'}}}}"""
async def main():
    meta={}
    async with async_playwright() as p:
        b,pg=await start(p,1280,800,2)
        async def snap(n,q={},tall=None,nav=False):
            if tall: await pg.set_viewport_size({"width":1280,"height":tall}); await pg.wait_for_timeout(1000)
            await pg.evaluate(MASK); await pg.evaluate(BLUR)
            if not nav: pass
            await pg.wait_for_timeout(400); await pg.screenshot(path=f"shots/{n}.png"); meta[n]=await pg.evaluate(BOX,q); print(n,meta[n])
        q={"hc":"HEAT CHECK","games":"GAMES","props":"PROPS","sc":"SCOUTING","watch":"WATCHLIST","navg":"Games","navs":"Scouting"}
        await snap("hm_home",q)
        await pg.evaluate(TAB,"games"); await pg.wait_for_timeout(2200); await snap("hm_games",{"n":"10 games tonight","m":"MATCHUP"})
        await pg.evaluate("[...document.querySelectorAll('button')].find(b=>/matchup/i.test(b.textContent)&&b.offsetParent)?.click()"); await pg.wait_for_timeout(2500); await snap("hm_match")
        await pg.keyboard.press("Escape"); await pg.reload(); await pg.wait_for_timeout(6000); await pg.evaluate("document.getElementById('gate').style.display='none'")
        await pg.evaluate(TAB,"stats"); await pg.wait_for_timeout(2200); await snap("hm_stats")
        await pg.evaluate("[...document.querySelectorAll('button')].find(b=>/scouting report/i.test(b.textContent)&&b.offsetParent)?.click()"); await pg.wait_for_timeout(2200); await snap("hm_scout")
        await b.close()
    json.dump(meta,open("shots/meta_h.json","w"))
asyncio.run(main())
