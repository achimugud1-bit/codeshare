(() => {
    const key = 'codeshare.theme';
    const valid = value => value === 'light' || value === 'dark';

    function preference() {
        try {
            for (const name of [key, 'codeshare-theme']) {
                const value = localStorage.getItem(name);
                if (valid(value)) return value;
            }
        } catch {
            // The current page can still use the system preference.
        }
        return matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
    }

    function setTheme(theme) {
        document.documentElement.dataset.theme = theme;
        const button = document.getElementById('btn-theme');
        if (button) button.textContent = theme === 'dark' ? 'Light theme' : 'Dark theme';
    }

    setTheme(preference());
    document.addEventListener('DOMContentLoaded', () => {
        const button = document.getElementById('btn-theme');
        setTheme(document.documentElement.dataset.theme);
        button.addEventListener('click', () => {
            const theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
            setTheme(theme);
            try { localStorage.setItem(key, theme); } catch { /* Current page only. */ }
        });
    });
})();
