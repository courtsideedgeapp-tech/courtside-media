import asyncio,json
from playwright.async_api import async_playwright
async def start(p,w=1280,h=800,dsf=1,video=None):
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=await b.new_page(viewport={"width":w,"height":h},device_scale_factor=dsf)
    def mk(f):
        async def r(route): await route.fulfill(path=f"tn/{f}.json",content_type="application/json",headers={"access-control-allow-origin":"*"})
        return r
    for f in("board","players"): await pg.route(f"**/data/{f}.json*",mk(f))
    await pg.goto("https://courtsideedgeapp-tech.github.io/",wait_until="load",timeout=60000)
    await pg.wait_for_timeout(6000)
    await pg.evaluate("document.getElementById('gate').style.display='none'")
    await pg.wait_for_timeout(2000)
    return b,pg
TAB="(t)=>{const e=document.querySelector('[data-tab=\"'+t+'\"]');e.click()}"
