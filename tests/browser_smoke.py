"""Optional browser smoke test, only against the explicit isolated test harness.
Run tests/browser_server.py on 8100 and Vite with test-only/vite.config.mjs (5273).
Requires playwright and a Chromium installation. Never use this against production.
"""
from playwright.sync_api import sync_playwright
import os
from pathlib import Path

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"), args=["--no-sandbox"])
    for name, width, height in [("desktop", 1440, 900), ("mobile", 390, 844)]:
        page = browser.new_page(viewport={"width": width, "height": height}, is_mobile=name=="mobile")
        page.goto("http://127.0.0.1:5273", wait_until="networkidle")
        page.get_by_text("What would you like to investigate?").wait_for()
        page.screenshot(path=f"reports/v2-{name}-assistant.png")
        if name=="mobile":
            page.get_by_role("button", name="Open menu").click()
        page.get_by_role("button", name="Dashboard", exact=True).click()
        page.get_by_text("Shipment records", exact=True).wait_for(timeout=30000)
        page.screenshot(path=f"reports/v2-{name}-dashboard.png")
        assert page.locator("body").evaluate("(e)=>e.scrollWidth<=window.innerWidth")
        if name=="mobile":
            page.get_by_role("button", name="Open menu").click()
        page.get_by_role("button", name="AI Assistant", exact=True).click()
        page.get_by_role("textbox", name="Message").fill("why shipment delay of shp0017")
        page.get_by_role("button", name="Send", exact=True).click()
        page.get_by_text("Test-only report.").wait_for(timeout=30000)
        page.screenshot(path=f"reports/v2-{name}-report.png")
        assert page.locator("body").evaluate("(e)=>e.scrollWidth<=window.innerWidth")
        page.close()
    browser.close()
print("Browser smoke passed")
