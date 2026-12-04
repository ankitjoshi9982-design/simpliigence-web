/* Homepage interactions. Vanilla JS, no jQuery, loaded with `defer`.
   Content is fully visible without this file; it only adds behaviour. */
(function () {
  var d = document, w = window, root = d.documentElement;
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var reduce = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- theme: auto / light / dark, live phase change ---------- */
  var LABEL = { auto: 'Theme: automatic by time of day', light: 'Theme: light', dark: 'Theme: dark' };
  function store(v) { try { localStorage.setItem('sg-theme', v); } catch (e) {} }
  function label() {
    var pref = root.getAttribute('data-pref') || 'auto';
    $$('[data-theme-toggle]').forEach(function (b) { b.setAttribute('aria-label', LABEL[pref]); b.setAttribute('title', LABEL[pref]); });
  }
  function apply(pref, fade) {
    var p = pref === 'light' ? 'day' : pref === 'dark' ? 'night' : (w.sgPhase ? w.sgPhase(new Date().getHours()) : 'day');
    if (fade && !reduce) { root.classList.add('theme-fade'); setTimeout(function () { root.classList.remove('theme-fade'); }, 700); }
    root.setAttribute('data-phase', p);
    root.setAttribute('data-mode', p === 'morning' || p === 'day' ? 'light' : 'dark');
    root.setAttribute('data-pref', pref);
    label();
  }
  label();
  var pinned = false;
  try { pinned = /^(morning|day|evening|night)$/.test(localStorage.getItem('sg-theme') || ''); } catch (e) {}
  $$('[data-theme-toggle]').forEach(function (b) {
    b.addEventListener('click', function () {
      var next = { auto: 'light', light: 'dark', dark: 'auto' }[root.getAttribute('data-pref') || 'auto'];
      pinned = false; store(next); apply(next, true);
    });
  });
  /* re-check every minute so an open tab turns dark at 17:00 */
  setInterval(function () { if (!pinned && (root.getAttribute('data-pref') || 'auto') === 'auto') apply('auto', true); }, 60000);

  /* ---------- sticky header state ---------- */
  var hdr = d.getElementById('hdr');
  function onScroll() { if (hdr) hdr.classList.toggle('scrolled', w.scrollY > 8); }
  w.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ---------- off-canvas panel (about + contact; nav on mobile) ---------- */
  var openBtn = d.querySelector('[data-panel-open]'), panel = d.getElementById('panel'), bg = d.querySelector('.panel-bg');
  function setPanel(open) {
    if (!panel) return;
    panel.hidden = !open; if (bg) bg.hidden = !open;
    if (openBtn) openBtn.setAttribute('aria-expanded', String(open));
    d.body.classList.toggle('lock', open);
    if (open) { var c = panel.querySelector('[data-panel-close]'); if (c) c.focus(); } else if (openBtn) openBtn.focus();
  }
  if (openBtn) openBtn.addEventListener('click', function () { setPanel(true); });
  $$('[data-panel-close]').forEach(function (b) { b.addEventListener('click', function () { setPanel(false); }); });
  if (panel) $$('a', panel).forEach(function (a) { a.addEventListener('click', function () { setPanel(false); }); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel && !panel.hidden) setPanel(false); });

  /* ---------- insight topic chips (visual filter state) ---------- */
  $$('.topics').forEach(function (g) {
    var bs = $$('button', g);
    bs.forEach(function (b) { b.addEventListener('click', function () { bs.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); }); });
  });

  /* ---------- tabs (services + hero blueprint) ---------- */
  $$('[data-tabs]').forEach(function (group) {
    var tabs = $$('[role="tab"]', group);
    function select(t) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', String(on));
        x.tabIndex = on ? 0 : -1;
        var panel = d.getElementById(x.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, n = null;
        if (k === 'ArrowDown' || k === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        if (k === 'ArrowUp' || k === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (n) { e.preventDefault(); n.focus(); select(n); }
      });
    });
  });

  /* ---------- testimonial carousel buttons (native scroll-snap underneath) ---------- */
  $$('[data-carousel]').forEach(function (c) {
    var track = c.querySelector('.track');
    function step(dir) { var card = track.querySelector('.post'); var dx = card ? card.getBoundingClientRect().width + 24 : 320; track.scrollBy({ left: dir * dx, behavior: reduce ? 'auto' : 'smooth' }); }
    $$('[data-prev]', c).forEach(function (b) { b.addEventListener('click', function () { step(-1); }); });
    $$('[data-next]', c).forEach(function (b) { b.addEventListener('click', function () { step(1); }); });
    track.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') step(1); if (e.key === 'ArrowLeft') step(-1); });
  });

  /* ---------- count-up stats (numbers are already in the HTML; this only animates) ---------- */
  if (!reduce && 'IntersectionObserver' in w) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target, end = parseFloat(el.getAttribute('data-count')), dec = (el.getAttribute('data-count').split('.')[1] || '').length, t0 = null;
        function f(ts) { if (!t0) t0 = ts; var k = Math.min(1, (ts - t0) / 1100); el.textContent = (end * (1 - Math.pow(1 - k, 3))).toFixed(dec); if (k < 1) requestAnimationFrame(f); }
        requestAnimationFrame(f); io.unobserve(el);
      });
    }, { threshold: 0.6 });
    $$('[data-count]').forEach(function (el) { io.observe(el); });
  }

  /* ---------- demo form: prototype only ---------- */
  $$('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = f.querySelector('.form-msg');
      if (!f.checkValidity()) { f.reportValidity(); return; }
      if (msg) msg.textContent = 'Thanks. In the live site this goes to Elementor Forms; nothing was sent from this prototype.';
    });
  });

  var y = d.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
})();
