import asyncio
from playwright.async_api import async_playwright
import os

async def generate_banner():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1080, "height": 1080})

        # Load the local HTML file
        path = os.path.abspath("banner.html")
        await page.goto(f"file://{path}")

        # Wait for images and fonts to load
        await page.wait_for_load_state("networkidle")
        # Adding a small sleep to ensure all transitions/renders are finished
        await asyncio.sleep(2)

        # Capture the screenshot
        await page.screenshot(path="moscow_banner.png", full_page=True)
        print("Banner generated: moscow_banner.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(generate_banner())
