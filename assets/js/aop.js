// AOP Lab "Atlas" site script.
(function () {
  // 1. Compact the header once the page scrolls (full lockup -> plain mark).
  var header = document.querySelector('.site-header');
  if (header && !header.classList.contains('is-fixed')) {
    var onScroll = function () { header.classList.toggle('is-compact', window.scrollY > 60); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // 2. Filter lists ([data-aop-filter]): buttons carry data-types (space-separated codes, empty = all);
  //    rows carry data-types. Groups (.year-group) with no visible rows are hidden too, and so are the
  //    in-page sections a hidden row links to (software details).
  document.querySelectorAll('[data-aop-filter]').forEach(function (box) {
    var buttons = box.querySelectorAll('.filters button');
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        buttons.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        var want = (b.getAttribute('data-types') || '').split(' ').filter(Boolean);
        box.querySelectorAll('[data-types]:not(button)').forEach(function (row) {
          var has = row.getAttribute('data-types').split(' ');
          row.hidden = want.length > 0 && !want.some(function (t) { return has.indexOf(t) !== -1; });
          // Software index: the package's detail section(s) further down follow its row.
          (row.getAttribute('data-sections') || '').split(' ').filter(Boolean).forEach(function (id) {
            var target = document.getElementById(id);
            if (target) { target.hidden = row.hidden; }
          });
        });
        box.querySelectorAll('.year-group').forEach(function (g) {
          g.hidden = !g.querySelector('[data-types]:not([hidden])');
        });
      });
    });
  });

  // 3. Home hero ([data-hero-map]): rotate the city maps. The first city is a plain <img>; the others are
  //    fetched as inline SVG and fill in ring by ring (g.r0..g.rN, see _hero.scss) from the peak-access hex.
  //    Starts paused for prefers-reduced-motion; the Pause button stops it for everyone else.
  var map = document.querySelector('[data-hero-map]');
  var data = map && map.querySelector('.map-cities');
  var cities = data ? JSON.parse(data.textContent) : [];
  if (map && cities.length > 1 && window.fetch) {
    var frame = map.querySelector('.map-frame');
    var note = map.querySelector('.map-note');
    var kicker = document.querySelector('[data-hero-kicker]');
    var btn = map.querySelector('.map-pause');
    var hold = parseInt(map.getAttribute('data-hold'), 10) || 4000;
    var paused = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var current = frame.querySelector('.map-layer');
    var idx = 0, timer = null, cache = {};

    var load = function (i) {
      var url = cities[i].url;
      if (!cache[url]) {
        cache[url] = fetch(url).then(function (r) {
          if (!r.ok) { throw new Error(url + ' ' + r.status); }
          return r.text();
        });
      }
      return cache[url];
    };

    var annotate = function (c) {
      var right = c.x > 520, lx = right ? 1000 : 0, anchor = right ? 'end' : 'start';
      note.querySelector('.note-pin').setAttribute('cx', c.x);
      note.querySelector('.note-pin').setAttribute('cy', c.y);
      note.querySelector('.note-lead').setAttribute('points', lx + ',48 ' + (right ? 700 : 300) + ',48 ' + c.x + ',' + (c.y - 11));
      note.querySelectorAll('text').forEach(function (t) { t.setAttribute('x', lx); t.setAttribute('text-anchor', anchor); });
      note.querySelector('.note-sub').textContent = c.note;
      frame.setAttribute('aria-label', c.title);
      if (kicker) { kicker.textContent = c.name + ' · 2019'; kicker.classList.remove('is-swapping'); }
      note.classList.add('is-shown');
    };

    var show = function (i) {
      return load(i).then(function (txt) {
        var holder = document.createElement('div');
        holder.innerHTML = txt;
        var svg = holder.querySelector('svg');
        svg.setAttribute('class', 'map-layer');
        svg.setAttribute('aria-hidden', 'true');
        svg.setAttribute('focusable', 'false');
        svg.querySelectorAll('g[class^="r"]').forEach(function (g) {
          g.style.setProperty('--ring', g.getAttribute('class').slice(1));
        });
        frame.insertBefore(svg, note);
        if (current) {
          var old = current;
          old.classList.add('is-out');
          setTimeout(function () { old.remove(); }, 600);
        }
        current = svg;
        note.classList.remove('is-shown');
        if (kicker) { kicker.classList.add('is-swapping'); }
        setTimeout(function () { annotate(cities[i]); }, 350);
        svg.getBoundingClientRect(); // commit the hidden state so the ring transitions run
        setTimeout(function () { svg.classList.add('is-in'); }, 30);
        load((i + 1) % cities.length); // prefetch the next city
      });
    };

    var schedule = function () {
      clearTimeout(timer);
      if (!paused) { timer = setTimeout(next, hold); }
    };
    var next = function () {
      idx = (idx + 1) % cities.length;
      show(idx).then(schedule, function () { paused = true; }); // on a failed fetch, stay on the current city
    };

    btn.hidden = false;
    var setLabel = function () {
      btn.textContent = btn.getAttribute(paused ? 'data-play' : 'data-pause');
      btn.setAttribute('aria-pressed', paused ? 'true' : 'false');
    };
    setLabel();
    btn.addEventListener('click', function () {
      paused = !paused;
      setLabel();
      if (paused) { clearTimeout(timer); } else { next(); }
    });

    if (!paused) { load(1); schedule(); }
  }
})();
