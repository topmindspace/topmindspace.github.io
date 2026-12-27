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


def check_theme(page, theme):
    expect(page.locator("html")).to_have_attribute("data-theme", theme)
    assert page.evaluate("""() => {
        const bg = getComputedStyle(document.documentElement).getPropertyValue('--page').trim();
        return document.querySelector('meta[name="theme-color"]').content === bg;
    }"""), "Browser theme color must match the page"
    icon = page.locator('link[rel="icon"]').evaluate("el => el.href")
    assert page.locator(".wordmark .mark").evaluate_all("""(marks, icon) =>
        marks.length === 2 && marks.every(mark => getComputedStyle(mark).backgroundImage.includes(icon))
    """, icon), "Header, footer and tab must share the same site icon"


def choose_theme(page, mode):
    page.locator("#themeToggle").click()
    page.locator(f'[data-mode="{mode}"]').click()
    expect(page.locator("#themeOptions")).to_be_hidden()
    expect(page.locator(f'[data-mode="{mode}"]')).to_have_attribute("aria-pressed", "true")


def check_daylight(browser, url):
    # The same instant should render different themes in different time zones,
    # even if the system color scheme disagrees with the local clock.
    for zone, start, end in (("Asia/Shanghai", "dark", "light"),
                             ("America/La_Paz", "light", "dark")):
        page = browser.new_page(timezone_id=zone, color_scheme=end)
        page.clock.install(time="2026-07-01T21:58:00Z")
        page.clock.pause_at("2026-07-01T21:59:59Z")
        page.goto(url)
        check_theme(page, start)
        page.clock.fast_forward(1000)
        check_theme(page, end)
        page.clock.resume()
        choose_theme(page, start)
        page.reload()
        check_theme(page, start)
        choose_theme(page, "auto")
        check_theme(page, end)
        assert page.evaluate("localStorage.getItem('topmind-theme')") is None
        page.locator("#themeToggle").press("Enter")
        page.keyboard.press("Escape")
        expect(page.locator("#themeToggle")).to_be_focused()
        expect(page.locator("#themeOptions")).to_be_hidden()
        page.close()


def check_selection(page):
    active = page.locator('.nav__link[aria-current="location"]')
    expect(active).to_have_count(1)
    assert active.evaluate("""node => {
        const style = getComputedStyle(node);
        return style.boxShadow === 'none' && style.borderBottomWidth === '0px' &&
            style.borderInlineStartWidth === '0px' && style.textDecorationLine === 'none';
    }"""), "The selected navigation link must not have an accent bar"


def exercise(browser, url, target, width):
    page = browser.new_page(viewport={"width": width, "height": 900}, timezone_id="UTC")
    page.clock.set_fixed_time("2026-07-01T12:00:00Z")
    page.set_default_timeout(7000)
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(url, wait_until="load")
    check_theme(page, "light")
    check_copy(page, "zh")
    expect(page.locator("h1")).to_have_text("Super Kanban")
    if width > 780:
        check_selection(page)
    expect(page.locator("#kanban-demo")).to_be_in_viewport()
    page.screenshot(path=str(target / f"home-{width}.png"))
    for host in ("minimax", "dsh"):
        control = page.locator(f'button[aria-controls="{host}-board"]')
        control.press("Enter")
        expect(control).to_have_attribute("aria-pressed", "true")
        expect(page.locator(".board__shot:visible")).to_have_count(1)
        shot = page.locator(f"#{host}-board")
        expect(shot).to_be_visible()
        assert shot.locator("img").evaluate("""async img => {
            await img.decode();
            return img.naturalWidth === Number(img.getAttribute('width')) &&
                img.naturalHeight === Number(img.getAttribute('height'));
        }""")
        shot.screenshot(path=str(target / f"{host}-{width}.png"))
    page.locator('.home-hero a[href="#install-kanban"]').click()
    expect(page.locator("#install-kanban h2")).to_be_in_viewport()
    page.locator(".source-jump").click()
    expect(page.locator("#sessions h2")).to_be_in_viewport()
    page.locator(".source-limits summary").click()
    for name in ("Codex", "Claude Code", "OpenCode", "WorkBuddy", "Antigravity", "pi", "Grok Build", "Cursor"):
        expect(page.locator("#sessions")).to_contain_text(name)
    if width < 500:
        page.locator("#navBurger").click()
        page.keyboard.press("Escape")
        expect(page.locator("#navBurger")).to_be_focused()
        page.locator("#navBurger").click()
        expect(page.locator("#navBurger")).to_have_attribute("aria-expanded", "true")
        check_selection(page)
        page.locator("#themeToggle").click()
        expect(page.locator("#navLinks")).to_be_hidden()
        expect(page.locator("#themeOptions")).to_be_in_viewport(ratio=1)
        page.locator("#navBurger").click()
        expect(page.locator("#themeOptions")).to_be_hidden()
    page.locator('nav a[href="#dsh-plugins"]').click()
    page.wait_for_url("**/#dsh-plugins")
    for locale in ("zh", "en"):
        if locale == "en":
            page.locator("#langToggle").click()
            expect(page.locator("html")).to_have_attribute("lang", "en")
            choose_theme(page, "dark")
            check_theme(page, "dark")
            check_copy(page, "en")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator("#sessions").screenshot(path=str(target / f"sources-{width}-{locale}.png"))
    card = page.locator("#recreations")
    gallery = "https://topmindspace.github.io/awesome-ai-recreations/"
    expect(card.locator("a.work__media")).to_have_attribute("href", gallery)
    expect(card.locator('a[href*="/cases/oc8/"]')).to_be_visible()
    expect(card.locator('a[href*="/cases/v8/"]')).to_be_visible()
    banner = card.locator("img")
    expect(banner).to_have_attribute("src", "assets/img/work/awesome-ai-recreations-cover.jpg")
    banner.scroll_into_view_if_needed()
    assert banner.evaluate("""async img => {
        await img.decode();
        const box = img.parentElement.getBoundingClientRect();
        return img.naturalWidth === 2048 && img.naturalHeight === 768 &&
            Math.abs(box.height - box.width * img.naturalHeight / img.naturalWidth) < 1;
    }"""), "The project banner must fit the card without cropping"
    card.screenshot(path=str(target / f"recreations-{width}.png"))
    expect(page.locator("#dsh-board")).to_be_visible()
    page.locator("#presentation summary").click()
    page.locator('#presentation a[href="presentation/#beautify"]').click()
    expect(page.locator("html")).to_have_attribute("lang", "en")
    check_theme(page, "dark")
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
    check_theme(page, "dark")
    page.locator('button[aria-controls="minimax-board"]').click()
    page.locator("#minimax-board").click()
    page.wait_for_url("**/kanban-minimax.webp")
    assert page.locator("img").evaluate("node => node.naturalWidth") == 1744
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
            check_daylight(browser, f"http://127.0.0.1:{server.server_port}/")
            for width in (390,1440):
                exercise(browser,f"http://127.0.0.1:{server.server_port}/",target,width)
            browser.close()
        finally:
            server.shutdown()
    print("Browser checks passed at 390 and 1440 px")


if __name__ == "__main__":
    main()
