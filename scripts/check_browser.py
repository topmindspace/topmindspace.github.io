"""Smoke-test public portfolio interactions in temporary browser profiles."""
import os
import shutil
import tempfile
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]


class Static(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def exercise(browser, url, target, width):
    page = browser.new_page(viewport={"width": width, "height": 900}, color_scheme="light")
    page.set_default_timeout(7000)
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(url, wait_until="load")
    card = page.locator("#super-mind")
    button = card.locator(".actions a")
    expect(button).to_have_text("查看高清封面 →")
    expect(card.locator("a")).to_have_count(2)
    for link in card.locator("a").all():
        expect(link).to_have_attribute("href", "assets/img/work/super-mind-cover.webp")
    if width < 500:
        page.locator("#navBurger").click()
        expect(page.locator("#navBurger")).to_have_attribute("aria-expanded", "true")
    page.locator('nav a[href="#dsh-plugins"]').click()
    page.wait_for_url("**/#dsh-plugins")
    for locale in ("zh", "en"):
        if locale == "en":
            page.locator("#langToggle").click()
            expect(button).to_have_text("View full-size cover →")
            page.locator("#themeToggle").click()
            expect(page.locator("html")).to_have_attribute("data-theme", "dark")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        card.locator("img").evaluate("img => img.decode()")
        # Capture the whole card even if it is below the fold.
        card.screenshot(path=str(target/f"cover-{width}-{locale}.png"),animations="disabled")
    page.locator("#langToggle").click()
    expect(button).to_have_text("查看高清封面 →")
    button.click()
    page.wait_for_url("**/super-mind-cover.webp")
    assert page.locator("img").evaluate("node => node.naturalWidth") == 1500
    assert not errors, errors
    page.close()


def main():
    chrome = os.environ.get("CHROME_BIN") or shutil.which("google-chrome") or shutil.which("chromium")
    with tempfile.TemporaryDirectory() as tmp, ThreadingHTTPServer(
        ("127.0.0.1",0),partial(Static,directory=str(ROOT))
    ) as server, sync_playwright() as pw:
        target = Path(os.environ.get("PREVIEW_DIR",tmp))
        target.mkdir(parents=True,exist_ok=True)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        try:
            browser = pw.chromium.launch(executable_path=chrome,headless=True)
            for width in (390,1440):
                exercise(browser,f"http://127.0.0.1:{server.server_port}/",target,width)
            browser.close()
        finally:
            server.shutdown()
    print("Browser checks passed at 390 and 1440 px")


if __name__ == "__main__":
    main()
