(() => {
    function initLanguage() {
        const toggle = document.getElementById('langToggle');
        if (!toggle || typeof I18n === 'undefined') return;

        async function change(load) {
            toggle.setAttribute('aria-busy', 'true');
            try {
                await load();
            } catch (error) {
                console.error(error);
            } finally {
                toggle.removeAttribute('aria-busy');
            }
        }

        toggle.hidden = false;
        change(I18n.init);
        toggle.addEventListener('click', () => {
            if (toggle.hasAttribute('aria-busy')) return;
            change(() => I18n.apply(I18n.getLang() === 'zh' ? 'en' : 'zh'));
        });
    }

    function initNav() {
        const header = document.getElementById('nav');
        const nav = document.getElementById('navLinks');
        const burger = document.getElementById('navBurger');
        if (!header || !nav || !burger) return;

        const mobile = matchMedia('(max-width: 780px)');
        let open = false;

        function setMenu(nextOpen) {
            open = nextOpen;
            header.classList.toggle('is-open', open);
            burger.setAttribute('aria-expanded', String(open));
            burger.setAttribute('aria-label', open ? burger.dataset.closeLabel : burger.dataset.openLabel);
        }

        header.dataset.menuReady = '';
        burger.hidden = false;
        burger.addEventListener('click', () => {
            setMenu(!open);
            if (open) nav.querySelector('.nav__link')?.focus({ preventScroll: true });
        });
        mobile.addEventListener('change', () => setMenu(false));
        document.addEventListener('i18n:applied', () => setMenu(open));
        document.addEventListener('click', (event) => {
            if (open && !nav.contains(event.target) && !burger.contains(event.target)) setMenu(false);
        });
        document.addEventListener('focusin', (event) => {
            if (open && !nav.contains(event.target) && !burger.contains(event.target)) setMenu(false);
        });
        header.addEventListener('keydown', (event) => {
            if (event.key !== 'Escape' || !open) return;
            setMenu(false);
            burger.focus();
        });

        const sections = [];
        for (const link of nav.querySelectorAll('.nav__link')) {
            const href = link.getAttribute('href');
            const target = href.startsWith('#') ? document.getElementById(href.slice(1)) : null;
            if (target) sections.push({ link, target });

            link.addEventListener('click', (event) => {
                if (!open || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
                setMenu(false);
                target?.focus({ preventScroll: true });
            });
        }

        if (!sections.length) return;
        const fromBottom = sections.slice().reverse();
        let current;
        let frame;

        function updateCurrent() {
            frame = undefined;
            const line = header.getBoundingClientRect().bottom + 34;
            const visible = fromBottom.find(({ target }) => target.getBoundingClientRect().top <= line);
            const atBottom = Math.ceil(window.scrollY + window.innerHeight) >= document.documentElement.scrollHeight;
            const next = (visible && atBottom ? fromBottom[0] : visible)?.link;
            if (next === current) return;
            current?.removeAttribute('aria-current');
            next?.setAttribute('aria-current', 'location');
            current = next;
        }

        function scheduleUpdate() {
            frame ??= requestAnimationFrame(updateCurrent);
        }

        window.addEventListener('scroll', scheduleUpdate, { passive: true });
        window.addEventListener('resize', scheduleUpdate);
        window.addEventListener('pageshow', scheduleUpdate);
        document.addEventListener('i18n:applied', scheduleUpdate);
        updateCurrent();
    }

    function initViews(group) {
        const buttons = group.querySelectorAll('button');
        for (const button of buttons) {
            button.addEventListener('click', () => {
                for (const view of buttons) {
                    view.setAttribute('aria-pressed', String(view === button));
                    document.getElementById(view.getAttribute('aria-controls')).hidden = view !== button;
                }
            });
        }
        group.hidden = false;
    }

    function fallbackCopy(text) {
        const field = document.createElement('textarea');
        const focused = document.activeElement;
        field.value = text;
        field.readOnly = true;
        field.style.position = 'fixed';
        field.style.opacity = '0';
        document.body.append(field);
        field.select();
        try {
            return document.execCommand('copy');
        } catch {
            return false;
        } finally {
            field.remove();
            focused?.focus({ preventScroll: true });
        }
    }

    function initCopy() {
        const status = document.getElementById('copyStatus');
        if (!status) return;

        for (const button of document.querySelectorAll('[data-copy]')) {
            const source = document.getElementById(button.dataset.copy);
            if (!source) continue;
            button.hidden = false;
            button.addEventListener('click', async () => {
                if (button.hasAttribute('aria-busy')) return;
                button.setAttribute('aria-busy', 'true');
                status.textContent = '';
                const text = source.textContent.trim();
                let copied;
                try {
                    await navigator.clipboard.writeText(text);
                    copied = true;
                } catch {
                    copied = fallbackCopy(text);
                } finally {
                    button.removeAttribute('aria-busy');
                }
                status.textContent = copied ? status.dataset.success : status.dataset.failure;
            });
        }
    }

    initNav();
    document.querySelectorAll('[data-views]').forEach(initViews);
    initLanguage();
    initCopy();
})();
