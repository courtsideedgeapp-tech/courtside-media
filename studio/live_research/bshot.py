import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"]); g=await b.new_page(viewport={"width":2000,"height":1400}); await g.goto("file:///home/claude/ev/board.html"); await g.wait_for_timeout(800); await g.screenshot(path="host_options.png",full_page=True); await b.close()
asyncio.run(m())
