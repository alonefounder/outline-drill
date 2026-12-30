import asyncio, time, re
from playwright.async_api import async_playwright

LIVE="https://alonefounder.github.io/outline-drill/"
async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        ctx = await browser.new_context(viewport={"width":1280,"height":720},
                                        record_video_dir="video",
                                        record_video_size={"width":1280,"height":720})
        page = await ctx.new_page()
        await page.goto(LIVE, wait_until="networkidle")
        await page.wait_for_timeout(1800)
        # self-checks panel below the fold
        await page.evaluate("document.querySelectorAll('section.card')[4].scrollIntoView({block:'center'})")
        await page.wait_for_timeout(2200)
        await page.evaluate("window.scrollTo(0,0)")
        await page.wait_for_timeout(1200)
        # pick a bank question
        await page.select_option("#qsel", index=2)
        await page.wait_for_timeout(700)
        await page.fill("#mins","1")
        await page.wait_for_timeout(500)
        await page.click("#start")
        # let the clock visibly run while filling beats
        beats = await page.query_selector_all(".beat textarea")
        scripts = [
            "Green hydrogen: zero-carbon fuel produced by electrolysis using renewable power; national mission targets 5 MMT by 2030.",
            "Body 1 - potential: steel/refinery feedstock, FAME successor schemes, PLI for electrolysers cuts import dependence.",
            "Body 2 - gaps: electrolyser manufacturing capacity, green premium 2-3x grey H2, storage and pipeline infrastructure nascent.",
            "Way ahead: viability gap funding, carbon contracts-for-difference, SECI bundled procurement, state-level single-window clearance.",
            "Conclusion: with phased mandates and cost-down support, India can convert a fuel-import burden into an export opportunity.",
        ]
        for i, txt in enumerate(scripts):
            await beats[i].type(txt, delay=12)
            await page.wait_for_timeout(1400)
        # budget bar turning red visible here if over; then lock
        await page.click("#submit")
        await page.wait_for_timeout(2600)
        await page.click("#unlock")
        await page.wait_for_timeout(800)
        # error log
        tags = await page.query_selector_all(".tag")
        await tags[1].click(); await page.wait_for_timeout(500)
        await tags[3].click(); await page.wait_for_timeout(500)
        await page.click("#save"); await page.wait_for_timeout(1200)
        await page.evaluate("document.querySelectorAll('section.card')[3].scrollIntoView({block:'start'})")
        await page.wait_for_timeout(1800)
        await page.evaluate("document.querySelectorAll('section.card')[4].scrollIntoView({block:'center'})")
        await page.wait_for_timeout(2200)
        await page.click("#csv"); await page.wait_for_timeout(1200)
        await page.evaluate("window.scrollTo(0,0)"); await page.wait_for_timeout(1200)
        video = page.video
        await ctx.close()
        path = await video.path()
        print("video:", path)
        await browser.close()
asyncio.run(main())
