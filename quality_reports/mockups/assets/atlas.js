// AOP Lab "Atlas" mockup helpers: renders real aopdata hexagons (Fortaleza 2019) into SVG maps,
// and compacts the header on scroll. Data: assets/fortaleza.js (from assets/export_fortaleza.R).
(function () {
  const RAMP = ['#F1EDE4', '#DCE3E6', '#BFCBD1', '#8FA5B1', '#4D6D7E', '#003049'];
  const D = window.FORTALEZA;

  function renderMap(svg, variable, opts) {
    if (!D || !svg || !D.cls[variable]) return;
    opts = opts || {};
    const pad = opts.pad || 10;
    svg.setAttribute('viewBox', `${-pad} ${-pad} ${D.w + 2 * pad} ${D.h + 2 * pad}`);
    const cls = D.cls[variable];
    const max = Math.max.apply(null, cls);
    let out = '';
    for (let i = 0; i < D.n; i++) {
      // stretch class index to the 6-step ramp when a variable has fewer breaks
      const k = max > 0 ? Math.round(cls[i] * 5 / max) : 0;
      out += `<polygon points="${D.p[i]}" fill="${RAMP[k]}" stroke="#FAF8F3" stroke-width="${opts.gap || 1.4}"/>`;
    }
    if (opts.origin) {
      const o = D.origin, r = 15;
      let pts = '';
      for (let k = 0; k < 6; k++) { const a = Math.PI / 180 * (60 * k + 30); pts += `${(o.x + r * Math.cos(a)).toFixed(1)},${(o.y + r * Math.sin(a)).toFixed(1)} `; }
      // label sits in the empty north-west corner (the coast), leader line runs to the origin cell
      const lx = 0, ly = 40, lw = 300;
      out += `<polygon points="${pts}" fill="#F77F00" stroke="#FAF8F3" stroke-width="3"/>`;
      out += `<polyline points="${lx},${ly + 8} ${lx + lw},${ly + 8} ${o.x - 12},${o.y - 10}" fill="none" stroke="#003049" stroke-width="1.5"/>`;
      out += `<text class="note" x="${lx}" y="${ly - 22}" font-size="28" paint-order="stroke" stroke="#FAF8F3" stroke-width="6">Centro</text>`;
      out += `<text class="note-sub" x="${lx}" y="${ly}" font-size="21" paint-order="stroke" stroke="#FAF8F3" stroke-width="6">${Math.round(o.jobs / 1000)} mil empregos em 60 min</text>`;
    }
    svg.innerHTML = out;
  }

  document.querySelectorAll('svg[data-map]').forEach(function (svg) {
    renderMap(svg, svg.dataset.map, { origin: svg.hasAttribute('data-origin'), gap: svg.dataset.gap ? +svg.dataset.gap : undefined });
  });

  // Header compacts after the hero starts to scroll away
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = function () { header.classList.toggle('is-compact', window.scrollY > 60); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  // Toggle groups (city pills, publication filters) — visual state only in the mockup
  document.querySelectorAll('[data-toggle-group]').forEach(function (group) {
    group.addEventListener('click', function (e) {
      const b = e.target.closest('button'); if (!b) return;
      group.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    });
  });
})();
