// Data-page mockups: render the plain H3 grid thumbnail (atlas.js skips unknown variables).
(function () {
  const D = window.FORTALEZA; if (!D) return;
  document.querySelectorAll('svg[data-map="grid"]').forEach(function (svg) {
    const pad = 10, gap = svg.dataset.gap || 1;
    svg.setAttribute('viewBox', `${-pad} ${-pad} ${D.w + 2 * pad} ${D.h + 2 * pad}`);
    let out = '';
    for (let i = 0; i < D.n; i++) out += `<polygon points="${D.p[i]}" fill="#DCE3E6" stroke="#4D6D7E" stroke-width="${gap}"/>`;
    svg.innerHTML = out;
  });
})();
