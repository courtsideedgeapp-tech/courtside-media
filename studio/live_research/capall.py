import asyncio,json
from base import *
W=1120
MASK="""()=>{const re=/\\b(DraftKings|FanDuel|BetMGM|Caesars|bet365|PrizePicks|Fanatics|ESPN BET|Underdog|BetRivers|Hard Rock)\\b/ig;
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(re.test(n.nodeValue))n.nodeValue=n.nodeValue.replace(re,'Market')}}"""
NAV="""()=>{for(const e of document.querySelectorAll('nav,#nav,.nav,.tabbar,.bnav'))if(getComputedStyle(e).position==='fixed')e.style.visibility='hidden';
for(const e of document.querySelectorAll('body *')){const s=getComputedStyle(e);if(s.position==='fixed'&&e.textContent.includes('Playbook')&&e.offsetHeight<140)e.style.visibility='hidden'}}"""
BOX="""(q)=>{const all=[...document.querySelectorAll('body *')].filter(e=>e.offsetParent||getComputedStyle(e).position==='fixed');const out={};for(const [k,t] of Object.entries(q)){const c=all.filter(e=>e.textContent.replace(/\\s+/g,' ').includes(t)).sort((a,b)=>a.textContent.length-b.textContent.length||a.offsetWidth*a.offsetHeight-b.offsetWidth*b.offsetHeight);if(c[0]){const r=c[0].getBoundingClientRect();out[k]=[r.x,r.y,r.width,r.height].map(Math.round)}else out[k]=null}return out}"""
async def main():
    meta={}
    async with async_playwright() as p:
        b,pg=await start(p,W,720,1.5)
        async def snap(name,q={},tall=None):
            await pg.evaluate(MASK)
            if tall: await pg.set_viewport_size({"width":W,"height":tall}); await pg.wait_for_timeout(900); await pg.evaluate(NAV); await pg.evaluate(MASK)
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"shots/{name}.png"); meta[name]=await pg.evaluate(BOX,q); print(name,meta[name])
            if tall: await pg.set_viewport_size({"width":W,"height":720}); await pg.wait_for_timeout(500)
        async def fresh():
            await pg.reload(); await pg.wait_for_timeout(6000); await pg.evaluate("document.getElementById('gate').style.display='none'"); await pg.wait_for_timeout(1000)
        await pg.evaluate(TAB,"games"); await pg.wait_for_timeout(2000); await snap("games",{"n":"10 games tonight"},1100)
        await pg.evaluate(TAB,"props"); await pg.wait_for_timeout(2000); await snap("props",{"bk":"Devin Booker","js":"Julian Strawther"},1200)
        async def open_(n):
            await pg.get_by_text(n).locator("visible=true").first.click(); await pg.wait_for_timeout(2200)
        async def tap(t,i=0):
            l=pg.locator("dialog[open],[role=dialog],.sheet").get_by_text(t).locator("visible=true"); await l.nth(i).click(); await pg.wait_for_timeout(1200)
        for n,k,win in[("Devin Booker","bk","L10"),("Julian Strawther","js","L5")]:
            await open_(n)
            q={"line":"PTS 30.5" if k=="bk" else "PTS 13.5","lean":"Lean under" if k=="bk" else "Coin flip over","l10":"L10","l5":"L5","season":"SEASON","proj":"Proj","read":"the read","who":"WHO'S OUT","mu":"MATCHUP","min":"MINUTES","log":"GAME LOG","out1":"games without him","show":"full read"}
            await snap(k+"_card",q,1900)
            try: await tap(win); await snap(k+"_win",q,1900)
            except Exception as e: print("win",str(e)[:80])
            try: await pg.evaluate("[...document.querySelectorAll('button,summary,div')].filter(e=>/Show the full read/.test(e.textContent)&&e.textContent.length<80).pop()?.click()"); await pg.wait_for_timeout(900)
            except Exception as e: print(e)
            q.update({"r1":"Projects","chk":"CHECK FIRST","up":"Role up","start":"lean: starting","last":"Last season at","mkt":"Line dropped","sac":"SAC ranks"})
            await snap(k+"_read",q,2200)
            for t in["MATCHUP","MINUTES"]:
                try: await tap(t); await snap(f"{k}_{t.lower()}",q,2600)
                except Exception as e: print(t,str(e)[:100])
            await fresh(); await pg.evaluate(TAB,"props"); await pg.wait_for_timeout(2000)
        await b.close()
    json.dump(meta,open("shots/meta.json","w"))
asyncio.run(main())
