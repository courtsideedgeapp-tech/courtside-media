import shadow,asyncio
from playwright.async_api import async_playwright
shadow.eye=lambda *a,**k:''
m=shadow.man('calm'); i=m.index('<path d="M300 14 C196 18'); body,head=m[:i],m[i:]
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); g=await b.new_page(viewport={"width":620,"height":660},device_scale_factor=2)
        for n,c in(('body',body),('head',head)):
            await g.set_content(f'<style>body{{margin:0;background:transparent}}svg{{display:block;width:620px;height:660px}}</style><svg viewBox="0 0 620 660">{shadow.D}{c}</svg>'); await g.wait_for_timeout(300); await g.screenshot(path=f'h_{n}.png',omit_background=True)
        await b.close()
asyncio.run(go())
