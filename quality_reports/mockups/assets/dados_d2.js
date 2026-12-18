// Seletor prototype: picker driven by one data table (this is what Hugo will emit from data/datasets.yaml).
(function () {
  const U = 'https://www.ipea.gov.br/geobr/aopdata/data/website_data/';
  const q = new URLSearchParams(location.search);
  const FUTURE = q.has('future');
  const yrs = (pat, list) => Object.fromEntries(list.map(y => [y, pat.replace('{y}', y)]));
  const base = [2017, 2018, 2019], more = FUTURE ? [2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025] : base;
  const DATA = [
    { id: 'access', fn: 'read_access', modes: [
      { id: 'active', arg: '"walk"', note: '# ou "bicycle"', name: 'A pé e bicicleta', what: 'Acesso a pé e de bicicleta', cov: '20 cidades', files: yrs('aop_access_active_{y}_v2.csv', more) },
      { id: 'pt', arg: '"public_transport"', name: 'Transporte público', what: 'Acesso por transporte público, pico da manhã', cov: 'Cidades com GTFS', files: yrs('aop_access_publictransport_{y}_v2.csv', FUTURE ? [2017, 2018, 2019, 2022, 2024, 2025] : base) },
      { id: 'car', arg: '"car"', name: 'Automóvel', what: 'Acesso por automóvel, pico da manhã', cov: '20 cidades', files: yrs('aop_access_car_{y}_v2.csv', FUTURE ? [2019, 2023, 2025] : [2019]) } ] },
    { id: 'landuse', fn: 'read_landuse', what: 'Empregos, saúde, escolas e CRAS por hexágono', cov: '20 cidades', files: yrs('aop_landuse_{y}_v2.csv', more) },
    { id: 'pop', fn: 'read_population', what: 'População por cor, sexo, idade e renda (Censo)', cov: '20 cidades', files: yrs('aop_population_{y}_v2.csv', [2010]), soon: [2022] },
    { id: 'grid', fn: 'read_grid', what: 'Hexágonos H3 resolução 9 com geometria', cov: '20 cidades', file: 'aop_hex_grid_v2.gpkg' } ];
  if (FUTURE) DATA[0].modes.forEach(m => m.soon = [2026]);

  const S = { theme: 'access', mode: 'pt', year: null };
  const $ = s => document.querySelector(s);
  const range = files => { const k = Object.keys(files).map(Number).sort(); return k.length > 1 ? `${k[0]}–${k[k.length - 1]}` : String(k[0]); };

  // card subtitles from data
  DATA.forEach(t => { const el = document.querySelector(`[data-theme="${t.id}"] small`); if (!el) return;
    if (t.file) el.textContent = 'GeoPackage';
    else { const all = Object.assign({}, ...(t.modes || [t]).map(m => m.files)); el.textContent = range(all); } });

  function current() { const t = DATA.find(d => d.id === S.theme); const m = t.modes ? t.modes.find(x => x.id === S.mode) : t; return { t, m }; }

  function render(fromUser) {
    const { t, m } = current();
    document.querySelectorAll('[data-theme]').forEach(b => b.setAttribute('aria-pressed', b.dataset.theme === S.theme));
    document.querySelectorAll('[data-mode]').forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === S.mode));
    $('#step-mode').hidden = !t.modes;
    $('#step-year').hidden = !!t.file;
    $('#step-year .n').textContent = t.modes ? '3' : '2';
    let hint = '';
    if (!t.file) {
      const ys = Object.keys(m.files).map(Number).sort((a, b) => b - a);
      if (!ys.includes(S.year)) { if (S.year && fromUser) hint = `${S.year} não existe para esta seleção; mostrando ${ys[0]}.`; S.year = ys[0]; }
      const soon = (m.soon || []).sort((a, b) => b - a);
      $('#year').innerHTML = soon.map(y => `<option disabled>${y} — em breve</option>`).join('') + ys.map(y => `<option${y === S.year ? ' selected' : ''}>${y}</option>`).join('');
      $('#year-hint').textContent = hint || `${ys.length} ${ys.length > 1 ? 'anos disponíveis' : 'ano disponível'}`;
      if (q.has('open')) $('#fake').innerHTML = soon.map(y => `<div class="off">${y} — em breve</div>`).join('') + ys.map(y => `<div class="${y === S.year ? 'sel' : ''}">${y}</div>`).join('');
    }
    const file = t.file || m.files[S.year];
    $('#fname').textContent = file;
    $('#what').textContent = m.what; $('#cov').textContent = m.cov;
    $('#fmt').innerHTML = t.file ? 'GeoPackage · abre no QGIS e ArcGIS' : 'CSV · junte à grade H3 por <code>id_hex</code>';
    $('#dl').href = U + file; $('#dl span').textContent = t.file ? 'Baixar GeoPackage' : 'Baixar CSV';
    const args = ['city = "all"'];
    if (t.modes) args.push(`mode = ${m.arg}`);
    if (!t.file) args.push(`year = ${S.year}`);
    if (t.file) args.push('geometry = TRUE');
    $('#snip').innerHTML = `${t.fn}(${args.join(',<br>&nbsp; ')})${m.note ? ' <span style="color:#7F99A6">' + m.note + '</span>' : ''}`;
  }

  document.querySelectorAll('[data-theme]').forEach(b => b.addEventListener('click', () => { S.theme = b.dataset.theme; render(true); }));
  document.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => { S.mode = b.dataset.mode; render(true); }));
  $('#year').addEventListener('change', e => { S.year = +e.target.value; render(true); });
  if (q.has('mode')) S.mode = q.get('mode');
  render(false);

  // full list (scales with years)
  const rows = [];
  DATA.forEach(t => (t.modes || [t]).forEach(m => {
    const name = { access: 'Acessibilidade', landuse: 'Uso do solo', pop: 'População', grid: 'Grade espacial H3' }[t.id];
    const ys = t.file ? `<a href="${U + t.file}">GeoPackage</a>` :
      (m.soon || []).map(y => `<span class="soon">${y} em breve</span>`).join('') +
      Object.keys(m.files).sort((a, b) => b - a).map(y => `<a href="${U + m.files[y]}">${y}</a>`).join('');
    rows.push(`<tr><td class="t">${name}${t.modes ? `<small>${m.name}</small>` : ''}</td><td><div class="ys">${ys}</div></td></tr>`);
  }));
  $('#flist').innerHTML = rows.join('');
  const n = DATA.reduce((a, t) => a + (t.file ? 1 : (t.modes || [t]).reduce((b, m) => b + Object.keys(m.files).length, 0)), 0);
  $('#allsum').textContent = `Ver todos os ${n} arquivos`;
  if (FUTURE) $('#example').hidden = false;
})();
