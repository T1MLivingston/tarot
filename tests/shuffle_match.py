"""Check that the Python mission shuffle draws the same cards as the website.

Runs real readings in the browser, then runs mission/solution.py with the same
answers, and compares the seed, the fan and the dealt cards.
"""
import datetime
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mission"))
import solution  # noqa: E402
from oscar_deck import CARDS, FEELS, SPREADS  # noqa: E402

PAGE = (ROOT / "index.html").as_uri()

CASES = [
    # name, question, topic, feel, spread, reversals on, picks (fan spots, 0 = leftmost)
    ("Maya", "Will my science project go well? I am nervous", "project", "stuck", "crew", True, [0, 2, 4, 6, 8]),
    ("", "", "curious", "curious", "three", True, [8, 7, 6]),
    ("Jordan", "Should I try out for the soccer team?", "friends", "worried", "three", True, [1, 4, 3]),
    ("Sam", "Mom says we are moving 🏠 next month", "change", "worried", "crew", True, [3, 1, 7, 0, 5]),
    ("Ana", "  What should I focus on in class?  ", "school", "excited", "one", True, [5]),
    ("Leo", "Can't stop playing games on my phone", "family", "stuck", "crew", False, [2, 3, 4, 5, 6]),
    ("Zoë", "Is my art good enough?", "project", "proud", "three", True, [0, 1, 2]),
]

failures = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    for name, q, topic, feel, spread, rev, picks in CASES:
        page.goto(PAGE)
        page.evaluate("localStorage.clear()")
        page.goto(PAGE)
        day = page.evaluate("new Date().toLocaleDateString('en-CA')")
        page.fill("#nm", name)
        page.fill("#q", q)
        page.click(f"label[for=topic-{topic}]")
        page.click(f"label[for=feel-{feel}]")
        page.click(f"label[for=spread-{spread}]")
        page.set_checked("#rev", rev)
        page.click("button[type=submit]")
        page.wait_for_timeout(200)
        site_seed = int(page.inner_text("#hSeed"))
        for k in picks:
            page.click(f'#fan button[data-k="{k}"]', force=True)
        page.wait_for_timeout(700)
        page.click("#all")
        page.wait_for_timeout(300)
        labels = page.eval_on_selector_all(".slot", "els => els.map(e => e.getAttribute('aria-label').replace('. Open card details', ''))")

        seed, weights, fan = solution.shuffle(name, q, topic, feel, spread, day)
        hand = solution.deal(seed, fan, picks, FEELS[feel][2] if rev else 0)
        expect = [
            f"{pos}: {CARDS[c][0]}{' reversed' if up else ''}"
            for pos, (c, up) in zip(SPREADS[spread][1], hand)
        ]
        ok = seed == site_seed and labels == expect
        print("OK  " if ok else "FAIL", repr(q)[:44].ljust(44), labels)
        if not ok:
            failures.append((q, site_seed, seed, labels, expect))
    browser.close()

for f in failures:
    print("\nMISMATCH:", f)
print("page errors:", errors)
assert not failures and not errors
print("OK. Python and the website agree on", len(CASES), "readings.")
