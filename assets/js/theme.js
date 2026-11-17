// Set the theme before the stylesheet paints, then wire up the control.
(() => {
    const root = document.documentElement;
    const themeColor = document.querySelector('meta[name="theme-color"]');
    const system = matchMedia('(prefers-color-scheme: dark)');
    const systemTheme = () => system.matches ? 'dark' : 'light';
    let saved;
    try { saved = localStorage.getItem('topmind-theme'); } catch {}
    let manual = saved === 'dark' || saved === 'light' ? saved : null;
    let toggle;

    function apply(theme) {
        root.dataset.theme = theme;
        if (themeColor) themeColor.content = theme === 'dark' ? '#161a14' : '#f7f7ef';
        toggle?.setAttribute('aria-pressed', String(theme === 'dark'));
    }

    apply(manual ?? systemTheme());
    system.addEventListener('change', () => {
        if (!manual) apply(systemTheme());
    });

    document.addEventListener('DOMContentLoaded', () => {
        toggle = document.getElementById('themeToggle');
        if (!toggle) return;
        toggle.hidden = false;
        toggle.setAttribute('aria-pressed', String(root.dataset.theme === 'dark'));
        toggle.addEventListener('click', () => {
            manual = root.dataset.theme === 'dark' ? 'light' : 'dark';
            apply(manual);
            try { localStorage.setItem('topmind-theme', manual); } catch {}
        });
    }, { once: true });
})();
