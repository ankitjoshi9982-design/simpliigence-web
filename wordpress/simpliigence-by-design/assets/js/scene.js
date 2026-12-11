/* Draws the hero sky scene and keeps it in step with the sun. Loaded with `defer`.
   Needs assets/js/sun.js to have run in <head>. */
(function () {
  var S = window.SG, D = document; if (!S) return;
  var $ = function (id) { return D.getElementById(id); };
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- build stars and an office skyline (seeded, so it looks the same every visit) ---------- */
  var seed = 11; function rnd() { seed = seed * 16807 % 2147483647; return seed / 2147483647; }
  var stars = $('stars');
  if (stars) {
    var h = ''; for (var i = 0; i < 110; i++) h += '<circle cx="' + (rnd() * 1440 | 0) + '" cy="' + (rnd() * 520 | 0) + '" r="' + (rnd() * 1.3 + .4).toFixed(1) + '" opacity="' + (rnd() * .6 + .4).toFixed(2) + '"/>';
    stars.innerHTML = h;
  }
  var far = $('far'), near = $('near'), wins = [];
  if (far && near) {
    var f = '';
    for (var x = -20; x < 1460;) {
      var side = x < 330 || x > 1080, w = 36 + rnd() * 60, ht = side ? 70 + rnd() * 140 : 26 + rnd() * 54;
      f += '<rect x="' + (x | 0) + '" y="' + (320 - ht | 0) + '" width="' + (w | 0) + '" height="' + (ht | 0) + '"/>'; x += w - 4;
    }
    far.innerHTML = f;
    var n = '', ws = '';
    for (x = -10; x < 1460;) {
      var edge = x < 260 || x > 1150, mid = x > 420 && x < 1020;
      var bw = 44 + rnd() * 58, bh = edge ? 150 + rnd() * 140 : mid ? 22 + rnd() * 46 : 70 + rnd() * 90, by = 320 - bh;
      n += '<rect x="' + (x | 0) + '" y="' + (by | 0) + '" width="' + (bw | 0) + '" height="' + (bh + 2 | 0) + '"/>';
      for (var wy = by + 12; wy < 306; wy += 17) for (var wx = x + 8; wx < x + bw - 10; wx += 13) {
        var t = rnd(); wins.push(t);
        ws += '<rect class="w" data-t="' + t.toFixed(2) + '" x="' + (wx | 0) + '" y="' + (wy | 0) + '" width="6" height="9"/>';
      }
      x += bw + 2 + rnd() * 8;
    }
    near.innerHTML = n + '<g id="wins">' + ws + '</g>';
  }
  var winEls = Array.prototype.slice.call(D.querySelectorAll('#wins .w'));

  /* ---------- office strip ---------- */
  var strip = $('teams');
  if (strip) strip.innerHTML = S.offices.map(function (o) {
    return '<div class="team"><span class="tm-city"><i class="tm-dot"></i>' + o.n + '</span><strong class="tm-time"></strong><span class="tm-state"></span></div>';
  }).join('');
  var teamEls = strip ? Array.prototype.slice.call(strip.querySelectorAll('.team')) : [];

  function svgPos(el, x, y) { el.setAttribute('cx', x.toFixed(1)); el.setAttribute('cy', y.toFixed(1)); }

  S.paint = function () {
    var s = S.state; if (!s) return;
    /* sun: rises on the left, sets on the right, height follows real elevation */
    /* the sun keeps to the open sky right of the headline, the moon to the left */
    var sx = 1130 + clamp((s.az - 90) / 180, 0, 1) * 200, sy = 500 - s.e * 10;
    var sunc = $('sunc'), halo = $('halo'), moon = $('moon'), cut = $('mcut');
    if (sunc) { svgPos(sunc, sx, Math.max(130, sy)); sunc.style.opacity = s.e > -2 ? 1 : 0; }
    if (halo) { svgPos(halo, sx, Math.min(Math.max(130, sy), 560)); halo.style.opacity = clamp((s.e + 8) / 8, 0, 1) * (s.e > 30 ? .55 : 1); }
    if (moon) {
      var maz = (s.az + 180) % 360, mx = 130 + clamp((maz - 90) / 180, 0, 1) * 190, my = clamp(260 + s.e * 4, 140, 220);
      svgPos(moon, mx, my); if (cut) svgPos(cut, mx + 12, my - 7);
      moon.style.opacity = s.e < -6 ? clamp((-6 - s.e) / 6, 0, 1) : 0;
    }
    if (stars) stars.style.opacity = clamp((-s.e - 6) / 8, 0, 1);
    /* office windows light up after dusk */
    var lit = s.k.win * .78;
    for (var i = 0; i < winEls.length; i++) winEls[i].classList.toggle('on', wins[i] < lit);

    /* greeting and our teams */
    var hr = s.min / 60, on = [], start = null;
    S.offices.forEach(function (o, j) {
      var lm = S.localMin(o.tz, s.utc), h = lm / 60, work = h >= 9 && h < 18;
      if (work) on.push(o); if (work && h < 11 && !start) start = o;
      if (teamEls[j]) {
        teamEls[j].classList.toggle('on', work);
        teamEls[j].querySelector('.tm-time').textContent = S.fmt(lm);
        teamEls[j].querySelector('.tm-state').textContent = work ? 'In the office' : 'After hours';
      }
    });
    var g = $('greet');
    if (g) {
      var team = on.length ? (start ? ' Our ' + start.n + ' team is just starting their day.' : ' Our ' + on[0].n + ' team is on right now.') : ' Our teams start again in a few hours.';
      var hello = hr >= 5 && hr < 12 ? 'Good morning.' : hr >= 12 && hr < 17 ? 'Good afternoon.' : hr >= 17 && hr < 21 ? 'Good evening.' : 'Working late?';
      if (hello === 'Working late?' && on.length) team = start ? ' So is our ' + start.n + ' team, just starting their day.' : ' So is our ' + on[0].n + ' team.';
      g.textContent = hello + team;
    }
    var live = $('teams-live'); if (live) live.textContent = on.length ? on.length + ' of ' + S.offices.length + ' offices in working hours' : 'All offices after hours';

    /* toggle label */
    var L = { auto: 'Light follows the sun where you are', light: 'Light: daytime', dark: 'Light: night-time' };
    Array.prototype.forEach.call(D.querySelectorAll('[data-sun-toggle]'), function (b) { b.setAttribute('aria-label', L[S.pref]); b.title = L[S.pref]; });

    /* review bar */
    var rt = $('rv-time'); if (rt) { rt.textContent = S.fmt(s.min) + ' · ' + s.name + ' · sun ' + Math.round(s.e) + '°'; }
    var rr = $('rv-range'); if (rr && D.activeElement !== rr) rr.value = Math.round(s.min / 5) * 5;
  };
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

  /* ---------- sun and moon toggle: auto -> light -> dark -> auto ---------- */
  Array.prototype.forEach.call(D.querySelectorAll('[data-sun-toggle]'), function (b) {
    b.addEventListener('click', function () {
      var next = { auto: 'light', light: 'dark', dark: 'auto' }[S.pref] || 'auto';
      if (!reduce) { D.documentElement.classList.add('theme-fade'); setTimeout(function () { D.documentElement.classList.remove('theme-fade'); }, 900); }
      S.setPref(next);
    });
  });

  /* ---------- review bar (?review): scrub through the day, jump to moments, change city ---------- */
  if (S.review) {
    var bar = D.createElement('div'); bar.className = 'review'; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Review controls');
    var cities = S.offices.map(function (o) { return '<option value="' + o.tz + '">' + o.n + '</option>'; }).join('');
    bar.innerHTML = '<div class="rv-top"><b id="rv-time"></b><label>Visitor in <select id="rv-city"><option value="' + S.tz + '">Your time zone</option>' + cities + '</select></label><button type="button" id="rv-live">Now</button></div>' +
      '<input type="range" id="rv-range" min="0" max="1435" step="5" aria-label="Time of day">' +
      '<div class="rv-moms">' + [['before-dawn', 'Before dawn'], ['dawn', 'Dawn'], ['morning', 'Morning'], ['midday', 'Midday'], ['afternoon', 'Afternoon'], ['golden', 'Golden hour'], ['dusk', 'Dusk'], ['evening', 'Evening'], ['night', 'Night']].map(function (m) {
        return '<button type="button" data-m="' + m[0] + '">' + m[1] + '</button>';
      }).join('') + '</div>';
    D.body.appendChild(bar);
    var range = $('rv-range');
    range.addEventListener('input', function () { S.pref = 'auto'; S.fixed = +range.value; S.compute(); });
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('[data-m]'); if (b) { S.pref = 'auto'; S.fixed = S.moment(b.getAttribute('data-m')); S.compute(); }
      if (e.target.id === 'rv-live') { S.fixed = null; S.pref = 'auto'; S.compute(); }
    });
    $('rv-city').addEventListener('change', function (e) { S.setPlace(e.target.value); });
    D.body.classList.add('has-review');
  }

  S.paint();
  /* keep up with the sun: re-check every minute, and when the tab comes back */
  setInterval(function () { if (S.fixed == null) S.compute(); }, 60000);
  D.addEventListener('visibilitychange', function () { if (!D.hidden && S.fixed == null) S.compute(); });
})();
