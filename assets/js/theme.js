// Apply the visitor's local clock before the stylesheet paints.
(() => {
    const root = document.documentElement;
    const themeColor = document.querySelector('meta[name="theme-color"]');
    const key = 'topmind-theme';
    const modeFor = value => value === 'dark' || value === 'light' ? value : 'auto';
    let mode = 'auto';
    let timer;
    let options;
    try { mode = modeFor(localStorage.getItem(key)); } catch {}

    function refresh() {
        clearTimeout(timer);
        let theme = mode;
        if (mode === 'auto') {
            const now = new Date();
            const hour = now.getHours();
            theme = hour >= 6 && hour < 18 ? 'light' : 'dark';
            // Re-read local time on the minute, including after a time zone change.
            timer = setTimeout(refresh, 60000 - now.getTime() % 60000);
        }
        if (root.dataset.theme !== theme) {
            root.dataset.theme = theme;
            if (themeColor) themeColor.content = theme === 'dark' ? '#161a14' : '#f7f7ef';
        }
        options?.querySelectorAll('[data-mode]').forEach(button => {
            button.setAttribute('aria-pressed', String(mode === button.dataset.mode));
        });
    }

    refresh();
    window.addEventListener('pageshow', event => {
        if (event.persisted) {
            try { mode = modeFor(localStorage.getItem(key)); } catch {}
        }
        refresh();
    });
    window.addEventListener('focus', refresh);
    document.addEventListener('visibilitychange', () => {
        if (!document.hidden) refresh();
    });
    window.addEventListener('storage', event => {
        if (event.key === key || event.key === null) {
            mode = modeFor(event.newValue);
            refresh();
        }
    });

    document.addEventListener('DOMContentLoaded', () => {
        const toggle = document.getElementById('themeToggle');
        options = document.getElementById('themeOptions');
        if (!toggle || !options) return;
        const picker = toggle.parentElement;
        picker.hidden = false;
        refresh();

        function setOpen(open) {
            options.hidden = !open;
            toggle.setAttribute('aria-expanded', String(open));
        }
        toggle.addEventListener('click', () => {
            toggle.focus({ preventScroll: true });
            setOpen(options.hidden);
        });
        options.addEventListener('click', event => {
            const choice = event.target.closest('[data-mode]');
            if (!choice) return;
            mode = choice.dataset.mode;
            try {
                if (mode === 'auto') localStorage.removeItem(key);
                else localStorage.setItem(key, mode);
            } catch {}
            refresh();
            setOpen(false);
            toggle.focus();
        });
        picker.addEventListener('keydown', event => {
            if (event.key === 'Escape' && !options.hidden) {
                setOpen(false);
                toggle.focus();
            }
        });
        function dismiss(event) {
            if (!options.hidden && !picker.contains(event.target)) setOpen(false);
        }
        document.addEventListener('click', dismiss);
        document.addEventListener('focusin', dismiss);
    }, { once: true });
})();
