(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const store = { get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch {} } };

  // Theme: saved choice, else system preference
  const root = document.documentElement, meta = $('meta[name="theme-color"]');
  const setTheme = t => { root.dataset.theme = t; if (meta) meta.content = t === 'dark' ? '#0B1F16' : '#F5F7F6'; $$('.theme-toggle').forEach(b => b.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme')); };
  setTheme(root.dataset.theme || 'light');
  $$('.theme-toggle').forEach(b => b.addEventListener('click', () => { const t = root.dataset.theme === 'dark' ? 'light' : 'dark'; setTheme(t); store.set('ck-theme', t); }));

  // Mobile menu
  const btn = $('.menu-btn'), nav = $('.mobile-nav');
  if (btn && nav) {
    const close = () => { btn.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); };
    btn.addEventListener('click', () => { const o = btn.getAttribute('aria-expanded') === 'true'; btn.setAttribute('aria-expanded', String(!o)); nav.classList.toggle('open', !o); });
    nav.addEventListener('click', e => e.target.closest('a') && close());
    document.addEventListener('keydown', e => e.key === 'Escape' && close());
  }

  // Header shadow line
  const header = $('.site-header'), onScroll = () => header.classList.toggle('scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Copy to clipboard with toast
  const toast = $('#toast');
  let timer;
  const say = msg => { toast.textContent = msg; toast.classList.add('show'); clearTimeout(timer); timer = setTimeout(() => toast.classList.remove('show'), 2200); };
  const copy = async text => {
    try { await navigator.clipboard.writeText(text); }
    catch { const t = document.createElement('textarea'); t.value = text; t.style.position = 'fixed'; t.style.opacity = '0'; document.body.append(t); t.select(); try { document.execCommand('copy'); } catch {} t.remove(); }
  };
  document.addEventListener('click', async e => {
    const el = e.target.closest('[data-copy]'); if (!el) return;
    await copy(el.dataset.copy);
    say(el.dataset.msg || 'Copied ' + el.dataset.copy);
  });

  // Offer category tabs
  const tabs = $$('.tab');
  if (tabs.length) tabs.forEach(t => t.addEventListener('click', () => {
    tabs.forEach(x => x.setAttribute('aria-pressed', String(x === t)));
    $$('.cat').forEach(c => { c.hidden = t.dataset.filter !== 'all' && c.dataset.cat !== t.dataset.filter; });
  }));

  // Back button: return to the previous page when it is on this site, otherwise go to the link's address
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-back]'); if (!b) return;
    try { if (document.referrer && new URL(document.referrer).origin === location.origin && history.length > 1) { e.preventDefault(); history.back(); } } catch {}
  });

  const y = $('#year'); if (y) y.textContent = new Date().getFullYear();
})();
