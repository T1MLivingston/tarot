"""Smoke test: run a full Crew spread reading and check for errors and overflow."""
import pathlib
from playwright.sync_api import sync_playwright

PAGE = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(PAGE)
    page.fill("#q", "Will my science project go well? I am nervous")
    page.click("label[for=topic-project]")
    page.click("label[for=feel-stuck]")
    page.click("label[for=spread-crew]")
    page.click("button[type=submit]")
    page.wait_for_timeout(300)
    for k in [0, 2, 4, 6, 8]:
        page.click(f'#fan button[data-k="{k}"]', force=True)
    page.wait_for_timeout(800)
    page.click("#all")
    page.wait_for_timeout(1800)
    entries = page.evaluate("document.querySelectorAll('.entry').length")
    has_summary = page.evaluate("!!document.querySelector('.sum')")
    page.screenshot(path="tests/reading.png", full_page=True)

    phone = browser.new_page(viewport={"width": 390, "height": 844})
    phone.goto(PAGE)
    phone_width = phone.evaluate("document.documentElement.scrollWidth")
    phone.screenshot(path="tests/phone.png", full_page=True)
    browser.close()

print("page errors:", errors)
print("entries:", entries, "summary:", has_summary, "phone scrollWidth:", phone_width)
assert not errors and entries == 5 and has_summary and phone_width == 390
print("OK")
