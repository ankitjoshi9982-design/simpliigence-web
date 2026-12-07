/* Simpliigence: time-of-day theme that follows the visitor's real sun.
   Loaded in <head> (not deferred) so the right light is set before the page paints.

   - Works out the sun's height for the visitor from their time zone and today's date.
     No location popup. Sun maths is the same approach as SunCalc, kept tiny.
   - Nine moments blend into each other: before dawn, dawn, morning, midday, afternoon,
     golden hour, dusk, evening, night.
   - The light changes (sky, sun/moon, warmth, shadows, office windows, stars, page background).
     The brand never changes: logo, navy, blue, gold and layout stay fixed. Night is deep navy.
   - Review links: ?time=dawn|morning|midday|afternoon|golden|dusk|evening|night
                   ?at=19:40   ?tz=Asia/Kolkata   ?review (shows a time slider)
   - Visitors can pick auto / light / dark with the sun-and-moon button. Stored as "sg-sun". */
(function () {
  var W = window, D = document, R = D.documentElement, rad = Math.PI / 180;

  /* Offices shown in the "our teams right now" strip and used by the greeting. Edit here. */
  var OFFICES = [
    { n: 'New Jersey', tz: 'America/New_York' },
    { n: 'Toronto', tz: 'America/Toronto' },
    { n: 'London', tz: 'Europe/London' },
    { n: 'Bengaluru', tz: 'Asia/Kolkata' }
  ];

  /* Approximate coordinates for common time zones. Unknown zones fall back to the UTC offset. */
  var TZ = {
    'America/New_York': [40.71, -74.0], 'America/Detroit': [42.33, -83.05], 'America/Toronto': [43.65, -79.38],
    'America/Chicago': [41.88, -87.63], 'America/Denver': [39.74, -104.99], 'America/Phoenix': [33.45, -112.07],
    'America/Los_Angeles': [34.05, -118.24], 'America/Vancouver': [49.28, -123.12], 'America/Edmonton': [53.55, -113.49],
    'America/Winnipeg': [49.9, -97.14], 'America/Halifax': [44.65, -63.57], 'America/Mexico_City': [19.43, -99.13],
    'America/Sao_Paulo': [-23.55, -46.63], 'America/Bogota': [4.71, -74.07], 'America/Anchorage': [61.22, -149.9],
    'Pacific/Honolulu': [21.31, -157.86], 'Europe/London': [51.51, -0.13], 'Europe/Dublin': [53.35, -6.26],
    'Europe/Lisbon': [38.72, -9.14], 'Europe/Paris': [48.86, 2.35], 'Europe/Berlin': [52.52, 13.4],
    'Europe/Madrid': [40.42, -3.7], 'Europe/Rome': [41.9, 12.5], 'Europe/Amsterdam': [52.37, 4.9],
    'Europe/Brussels': [50.85, 4.35], 'Europe/Zurich': [47.37, 8.54], 'Europe/Stockholm': [59.33, 18.07],
    'Europe/Warsaw': [52.23, 21.01], 'Europe/Athens': [37.98, 23.73], 'Europe/Istanbul': [41.01, 28.98],
    'Europe/Moscow': [55.76, 37.62], 'Asia/Dubai': [25.2, 55.27], 'Asia/Riyadh': [24.71, 46.68],
    'Asia/Karachi': [24.86, 67.01], 'Asia/Kolkata': [12.97, 77.59], 'Asia/Calcutta': [12.97, 77.59],
    'Asia/Dhaka': [23.81, 90.41], 'Asia/Singapore': [1.35, 103.82], 'Asia/Kuala_Lumpur': [3.14, 101.69],
    'Asia/Bangkok': [13.76, 100.5], 'Asia/Jakarta': [-6.2, 106.85], 'Asia/Manila': [14.6, 120.98],
    'Asia/Hong_Kong': [22.32, 114.17], 'Asia/Shanghai': [31.23, 121.47], 'Asia/Tokyo': [35.68, 139.69],
    'Asia/Seoul': [37.57, 126.98], 'Australia/Sydney': [-33.87, 151.21], 'Australia/Melbourne': [-37.81, 144.96],
    'Australia/Perth': [-31.95, 115.86], 'Pacific/Auckland': [-36.85, 174.76], 'Africa/Johannesburg': [-26.2, 28.05],
    'Africa/Lagos': [6.52, 3.38], 'Africa/Cairo': [30.04, 31.24], 'Africa/Nairobi': [-1.29, 36.82]
  };

  /* ---------- small helpers ---------- */
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function smooth(t) { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); }
  function hx(h) { return [1, 3, 5].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); }
  function toh(c) { return '#' + c.map(function (v) { return Math.round(v).toString(16).padStart(2, '0'); }).join(''); }
  function mix(a, b, t) { var A = hx(a), B = hx(b); return toh(A.map(function (v, i) { return v + (B[i] - v) * t; })); }
  function lum(h) { var c = hx(h).map(function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; }
  function contrast(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }

  var fmts = {};
  function tzOff(tz, utc) {
    var f = fmts[tz];
    if (!f) { try { f = fmts[tz] = new Intl.DateTimeFormat('en-US', { timeZone: tz, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' }); } catch (e) { return -new Date(utc).getTimezoneOffset(); } }
    var p = {}; f.formatToParts(new Date(utc)).forEach(function (x) { p[x.type] = +x.value; });
    return Math.round((Date.UTC(p.year, p.month - 1, p.day, p.hour % 24, p.minute) - utc) / 6e4);
  }
  function localMin(tz, utc) { return (((utc / 6e4 + tzOff(tz, utc)) % 1440) + 1440) % 1440; }
  function utcAt(tz, min) {
    var now = Date.now(), l = new Date(now + tzOff(tz, now) * 6e4);
    var g = Date.UTC(l.getUTCFullYear(), l.getUTCMonth(), l.getUTCDate(), 0, min);
    var u = g - tzOff(tz, g) * 6e4; return g - tzOff(tz, u) * 6e4;
  }
  function fmt(min) { min = ((Math.round(min) % 1440) + 1440) % 1440; var h = Math.floor(min / 60), m = min % 60; return ((h % 12) || 12) + ':' + String(m).padStart(2, '0') + ' ' + (h < 12 ? 'am' : 'pm'); }

  /* Sun position: elevation (degrees), azimuth (degrees from north), morning flag */
  function sun(utc, lat, lon) {
    var d = new Date(utc), y0 = Date.UTC(d.getUTCFullYear(), 0, 0), n = Math.floor((utc - y0) / 864e5);
    var dec = 23.44 * Math.sin(2 * Math.PI * (284 + n) / 365) * rad, B = 2 * Math.PI * (n - 81) / 364;
    var eot = 9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B);
    var st = d.getUTCHours() + d.getUTCMinutes() / 60 + lon / 15 + eot / 60, H = 15 * (st - 12) * rad, p = lat * rad;
    var el = Math.asin(Math.sin(p) * Math.sin(dec) + Math.cos(p) * Math.cos(dec) * Math.cos(H));
    var az = (Math.atan2(Math.sin(H), Math.cos(H) * Math.sin(p) - Math.tan(dec) * Math.cos(p)) / rad + 180 + 360) % 360;
    return { e: el / rad, az: az, m: Math.sin(H) < 0 };
  }

  /* ---------- the sky, by sun elevation. Dawn and dusk have their own warmth. ---------- */
  var SKY = [
    [-18, { top: '#071533', mid: '#0d2147', bot: '#1a2f5c', glow: '#2a3f73', sun: '#FF8A3D', bld: '#0a1830', win: 1 }],
    [-8, { top: '#102548', mid: '#24427a', bot: '#4a5f94', glow: '#6a6fa8', sun: '#FF8A3D', bld: '#122848', win: .9 }],
    [-3, { dawn: { top: '#2c4a86', mid: '#8c86b8', bot: '#f2b4a0', glow: '#f6b8a4', sun: '#FF9A5A', bld: '#2e3f69', win: .55 },
           dusk: { top: '#233d7a', mid: '#9a6f9e', bot: '#f39a62', glow: '#ff9b55', sun: '#FF8A3D', bld: '#3a3458', win: .6 } }],
    [2, { dawn: { top: '#5d86c9', mid: '#a9c3e6', bot: '#ffd9a8', glow: '#FFCB64', sun: '#FFB04A', bld: '#5b6f99', win: .22 },
          dusk: { top: '#4f78bf', mid: '#e2a57a', bot: '#ffb35c', glow: '#FFB422', sun: '#FF9A3D', bld: '#6a5a74', win: .28 } }],
    [9, { dawn: { top: '#6A92D6', mid: '#AAC1E7', bot: '#FDE7C4', glow: '#FFE1A7', sun: '#FFC04D', bld: '#8da3c8', win: .04 },
          dusk: { top: '#6A92D6', mid: '#C7D9F3', bot: '#FFE1A7', glow: '#FFCB64', sun: '#FFB422', bld: '#9a9ab4', win: .06 } }],
    [35, { top: '#73A1E2', mid: '#C7D9F3', bot: '#F1F6FC', glow: '#FFFFFF', sun: '#FFF3CF', bld: '#C7D9F3', win: 0 }]
  ];
  function sky(e, morning) {
    function pick(k) { return k.dawn ? (morning ? k.dawn : k.dusk) : k; }
    if (e <= SKY[0][0]) return pick(SKY[0][1]);
    if (e >= SKY[SKY.length - 1][0]) return pick(SKY[SKY.length - 1][1]);
    var i = 0; while (e > SKY[i + 1][0]) i++;
    var a = pick(SKY[i][1]), b = pick(SKY[i + 1][1]), t = (e - SKY[i][0]) / (SKY[i + 1][0] - SKY[i][0]), o = {};
    for (var f in a) o[f] = typeof a[f] === 'number' ? a[f] + (b[f] - a[f]) * t : mix(a[f], b[f], t);
    return o;
  }

  /* ---------- page colours: brand light, warm (gold-tinted) light, brand navy ---------- */
  var KEYS = ['bg', 'bg-alt', 'surface', 'surface-2', 'line', 'line-2', 'soft', 'band', 'band-2', 'ftr'];
  var LIGHT = { 'bg': '#FFFFFF', 'bg-alt': '#F7F9FB', 'surface': '#FFFFFF', 'surface-2': '#F4F6F9', 'line': '#E9EDF4', 'line-2': '#C7D9F3', 'soft': '#EAEFF9', 'band': '#102548', 'band-2': '#153262', 'ftr': '#102548' };
  var WARM = { 'bg': '#FFFBF2', 'bg-alt': '#FCF6EB', 'surface': '#FFFFFF', 'surface-2': '#FBF3E4', 'line': '#F2E8D6', 'line-2': '#EBD8B4', 'soft': '#FDF0D5', 'band': '#102548', 'band-2': '#1D4589', 'ftr': '#102548' };
  var NAVY = { 'bg': '#102548', 'bg-alt': '#153262', 'surface': '#163465', 'surface-2': '#1D4589', 'line': '#2A4573', 'line-2': '#3F5A8C', 'soft': '#1C3A6B', 'band': '#0B1A33', 'band-2': '#153262', 'ftr': '#0B1A33' };
  var INK_L = { 'heading': '#102548', 'text': '#4F4F4F', 'muted': '#7A7B7D', 'accent-text': '#2A63C4', 'accent-hover': '#1F4A90' };
  var INK_D = { 'heading': '#FFFFFF', 'text': '#C7D9F3', 'muted': '#A5B7D3', 'accent-text': '#9DBDEB', 'accent-hover': '#6A92D6' };

  /* ---------- where is the visitor, and what time are we showing ---------- */
  var q = new URLSearchParams(location.search);
  var here = 'UTC'; try { here = Intl.DateTimeFormat().resolvedOptions().timeZone || 'UTC'; } catch (e) {}
  var S = W.SG = { offices: OFFICES, fmt: fmt, localMin: localMin, tzOff: tzOff, utcAt: utcAt, sun: sun, sky: sky, review: q.has('review') };
  function setPlace(tz) {
    S.tz = tz;
    var c = TZ[tz]; if (!c) { var off = tzOff(tz, Date.now()) / 60; c = [35, clamp(off * 15, -180, 180)]; }
    S.lat = c[0]; S.lon = c[1];
  }
  setPlace(q.get('tz') || here);

  var pref = 'auto'; try { pref = localStorage.getItem('sg-sun') || 'auto'; } catch (e) {}
  if (!/^(auto|light|dark)$/.test(pref)) pref = 'auto';
  S.pref = pref;

  /* Find the minute of today when a named moment happens for the visitor's location */
  S.moment = function (name) {
    var pts = [], best = null, bestV = Infinity, mx = -90;
    for (var t = 0; t < 1440; t += 5) { var p = sun(utcAt(S.tz, t), S.lat, S.lon); pts.push([t, p.e, p.m]); if (p.e > mx) mx = p.e; }
    var score = {
      'before-dawn': function (p) { return p[2] && p[0] < 720 ? Math.abs(p[1] + 9) : 999; },
      dawn: function (p) { return p[2] ? Math.abs(p[1] + 1.5) : 999; },
      morning: function (p) { return p[2] ? Math.abs(p[1] - Math.min(18, mx * .5)) : 999; },
      midday: function (p) { return -p[1]; },
      afternoon: function (p) { return !p[2] ? Math.abs(p[1] - Math.min(28, mx * .65)) : 999; },
      golden: function (p) { return !p[2] ? Math.abs(p[1] - 4) : 999; },
      dusk: function (p) { return !p[2] ? Math.abs(p[1] + 2.5) : 999; },
      evening: function (p) { return !p[2] && p[0] > 720 ? Math.abs(p[1] + 9) : 999; },
      night: function (p) { return p[0] >= 1260 || p[0] < 180 ? Math.abs(p[0] >= 1260 ? p[0] - 1380 : p[0] + 60) - (p[1] < -14 ? 500 : 0) : 999; }
    }[name];
    if (!score) return null;
    pts.forEach(function (p) { var v = score(p); if (v < bestV) { bestV = v; best = p[0]; } });
    return best;
  };
  S.fixed = null;
  var tq = q.get('time'), at = q.get('at');
  if (tq) { tq = tq.toLowerCase(); tq = { 'golden-hour': 'golden', noon: 'midday', 'before dawn': 'before-dawn' }[tq] || tq; S.fixed = S.moment(tq); }
  if (at && /^\d{1,2}:\d{2}$/.test(at)) { var hm = at.split(':'); S.fixed = (+hm[0] % 24) * 60 + (+hm[1] % 60); }

  function phaseName(e, m, min) {
    if (e < -12) return m && min < 720 ? 'Before dawn' : 'Night';
    if (e < -4) return m ? 'Before dawn' : 'Evening';
    if (e < 1) return m ? 'Dawn' : 'Dusk';
    if (e < 10) return m ? 'Morning' : 'Golden hour';
    return min < 690 ? 'Morning' : min < 810 ? 'Midday' : 'Afternoon';
  }

  /* ---------- compute and apply ---------- */
  S.compute = function () {
    var utc = S.fixed != null ? utcAt(S.tz, S.fixed) : Date.now();
    var p = sun(utc, S.lat, S.lon), min = localMin(S.tz, utc);
    if (S.pref === 'light') p = { e: 45, az: 180, m: false };
    if (S.pref === 'dark') p = { e: -20, az: 0, m: false };
    var k = sky(p.e, p.m);
    var night = smooth((-3.5 - p.e) / 2);                       /* page turns navy over ~1-2 degrees of sun */
    var warm = p.e > -2 && p.e < 12 ? (p.e < 3 ? (p.e + 2) / 5 : (12 - p.e) / 9) * (p.m ? .55 : 1) : 0;
    warm = clamp(warm, 0, 1) * (1 - night);
    var dark = night >= .5;
    var st = R.style, i;
    for (i = 0; i < KEYS.length; i++) {
      var key = KEYS[i], v = mix(mix(LIGHT[key], WARM[key], warm), NAVY[key], night);
      st.setProperty('--' + key, v);
    }
    var ink = dark ? INK_D : INK_L;
    for (var ik in ink) st.setProperty('--' + ik, ink[ik]);
    st.setProperty('--logo-filter', dark ? 'none' : 'brightness(0)');
    st.setProperty('--logo-op', dark ? '.75' : '.5');
    st.setProperty('color-scheme', dark ? 'dark' : 'light');

    /* shadows fall away from the sun, longer when the sun is low */
    var sunUp = p.e > 0;
    var dx = sunUp ? Math.round(clamp((180 - p.az) / 120, -1, 1) * 10) : 0;
    var dy = sunUp ? Math.round(8 + Math.max(0, 25 - p.e) / 3) : 10;
    var sc = mix('#102548', k.glow, warm * .5);
    var sa = Math.round(clamp(.14 + Math.max(0, 25 - p.e) * .004, .12, .24) * 255).toString(16).padStart(2, '0');
    st.setProperty('--shadow', dark ? '0 1px 2px rgba(0,0,0,.2), 0 12px 32px -12px rgba(0,0,0,.45)' : '0 1px 2px rgba(16,37,72,.04), ' + dx + 'px ' + dy + 'px 32px -12px ' + sc + sa);
    st.setProperty('--shadow-lg', dark ? '0 0 0 1px rgba(255,255,255,.04), 0 40px 80px -32px rgba(0,0,0,.6), 0 0 60px -20px ' + k.glow + '33' : (dx * 2) + 'px ' + (dy * 2 + 16) + 'px 80px -32px ' + sc + sa);

    /* sky */
    st.setProperty('--sky-top', k.top); st.setProperty('--sky-mid', k.mid); st.setProperty('--sky-bot', k.bot);
    st.setProperty('--sky-glow', k.glow); st.setProperty('--sun-c', k.sun);
    st.setProperty('--bld', k.bld); st.setProperty('--bld-far', mix(k.bot, k.bld, .5));
    st.setProperty('--win-off', mix(k.bld, '#FFFFFF', .1));
    var behind = mix(k.top, k.mid, .55), skyDark = contrast('#FFFFFF', behind) > contrast('#102548', behind);
    st.setProperty('--hero-ink', skyDark ? '#FFFFFF' : '#102548');
    st.setProperty('--hero-sub', skyDark ? '#E9EDF4' : '#153262');
    st.setProperty('--scrim', skyDark ? mix(k.top, '#102548', .35) + '99' : '#FFFFFF66');
    st.setProperty('--hero-shadow', skyDark ? '0 1px 18px rgba(16,37,72,.45)' : '0 1px 14px rgba(255,255,255,.45)');

    R.setAttribute('data-mode', dark ? 'dark' : 'light');
    R.setAttribute('data-sky', skyDark ? 'dark' : 'light');
    R.setAttribute('data-phase', dark ? (p.e < -12 ? 'night' : 'evening') : (p.m && p.e < 20 ? 'morning' : 'day'));
    R.setAttribute('data-pref', S.pref);
    S.state = { e: p.e, az: p.az, m: p.m, min: min, utc: utc, k: k, warm: warm, night: night, name: phaseName(p.e, p.m, min) };
    if (S.paint) S.paint();
    return S.state;
  };
  S.setPref = function (v) { S.pref = v; try { localStorage.setItem('sg-sun', v); } catch (e) {} S.compute(); };
  S.setPlace = function (tz) { setPlace(tz); S.compute(); };
  S.compute();
})();
