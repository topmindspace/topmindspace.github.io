"""Smoke-test public portfolio interactions in temporary browser profiles."""
import json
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


def check_copy(page, locale):
    """Check rendered copy as well as the no-JS Chinese defaults."""
    labels = json.loads((ROOT / "i18n" / f"{locale}.json").read_text(encoding="utf-8"))
    mismatches = page.evaluate("""labels => {
        const errors = [];
        for (const node of document.querySelectorAll('[data-i18n]')) {
            const key = node.dataset.i18n;
            if (labels[key] !== node.textContent) errors.push(key);
        }
        for (const node of document.querySelectorAll('[data-i18n-attr], [data-i18n-meta]')) {
            for (const spec of (node.dataset.i18nAttr || node.dataset.i18nMeta).split(';')) {
                const [attr, key] = spec.split(':');
                if (labels[key] !== node.getAttribute(attr)) errors.push(key);
            }
        }
        return errors;
    }""", labels)
    assert not mismatches, (locale, mismatches)


def exercise(browser, url, target, width):
    page = browser.new_page(viewport={"width": width, "height": 900}, color_scheme="light")
    page.set_default_timeout(7000)
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(url, wait_until="load")
    check_copy(page, "zh")
    for view in ("oc-shell", "oc-arm", "oc-body"):
        control = page.locator(f'button[aria-controls="{view}"]')
        control.press("Enter")
        expect(control).to_have_attribute("aria-pressed", "true")
        expect(page.locator(".specimen img:visible")).to_have_count(1)
        image = page.locator("#" + view)
        expect(image).to_be_visible()
        image.evaluate("img => img.decode()")
    page.screenshot(path=str(target / f"home-{width}.png"))
    page.locator(".home-hero .btn").click()
    page.wait_for_url("**/#projects")
    for image in page.locator(".section--dsh img").all():
        assert image.evaluate("""async img => {
            await img.decode();
            return img.naturalWidth === Number(img.getAttribute('width')) &&
                img.naturalHeight === Number(img.getAttribute('height'));
        }""")
    card = page.locator("#super-mind")
    button = card.locator(".actions a")
    expect(button).to_have_text("查看高清封面 →")
    expect(card.locator("a")).to_have_count(2)
    for link in card.locator("a").all():
        expect(link).to_have_attribute("href", "assets/img/work/super-mind-cover.webp")
    if width < 500:
        page.locator("#navBurger").click()
        page.keyboard.press("Escape")
        expect(page.locator("#navBurger")).to_be_focused()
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
            check_copy(page, "en")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        card.locator("img").evaluate("img => img.decode()")
        # Capture the whole card even if it is below the fold.
        card.screenshot(path=str(target/f"cover-{width}-{locale}.png"),animations="disabled")
    page.locator("#presentation summary").click()
    page.locator('#presentation a[href="presentation/#beautify"]').click()
    expect(page.locator("html")).to_have_attribute("lang", "en")
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    expect(page.locator("#beautify")).to_be_in_viewport()
    check_copy(page, "en")
    page.locator('a[href="#install"]').click()
    # Exercise the copy button without changing the system clipboard.
    page.evaluate("""() => Object.defineProperty(navigator, 'clipboard', {
        value: {writeText: async text => { window.copied = text; }}
    })""")
    page.locator("[data-copy]").click()
    assert page.evaluate("window.copied") == page.locator("#install-command").inner_text()
    expect(page.locator("#copyStatus")).not_to_be_empty()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator("#langToggle").click()
    expect(page.locator("html")).to_have_attribute("lang", "zh-CN")
    check_copy(page, "zh")
    page.locator(".topbar .wordmark").click()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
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
