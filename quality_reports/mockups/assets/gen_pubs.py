import re, sys, pathlib, urllib.parse, html
root = pathlib.Path(sys.argv[1]); pubdir = root/'content/pt/publication'
mock = root/'quality_reports/mockups/publicacoes.html'
# (folder, authors-html, venue, type) in display order
P = {
'2026':[
('2026_NT_contribuicao_social','<b>Pereira, R.H.M.</b>, <b>Bazolli, A.</b>, Carvalho, C.H.R., Furtado, B., Pompermayer, F.M.','Nota Técnica Ipea','relatório'),
('2026_TD3224_gratuidade_idosos','Vieira, R.S., <b>Pereira, R.H.M.</b>, Emanuel, L., Alves, P.J.','Texto para Discussão Ipea','relatório'),
('2026_Cities_congestion_as_lost_access','<b>Tomasiello, D.</b>, <b>Nadalin, V.</b>, <b>Pereira, R.H.M.</b>','Cities','artigo'),
('2026_JTG_access_capability_space_time_geography_paris','Liao, Y., <b>Pereira, R.H.M.</b>, Gil, J., De Sojo Caso, S., Alessandretti, L.','Journal of Transport Geography','artigo'),
('2026_DADOS_censobr','<b>Pereira, R.H.M.</b>, Barbosa, R.','Dados','artigo'),
('2026_ERL_refining_urban_typologies','Wagner, F., Nachtigall, F., Milojevic-Dupont, N. … <b>Pereira, R.H.M.</b>, Gonzalez, M., Creutzig, F.','Environmental Research Letters','artigo'),
],
'2025':[
('2026_JTG_tavel_time_variability_competition_accessibility','<b>Braga, C.K.V.</b>, Loureiro, C.F.G., <b>Pereira, R.H.M.</b>','Journal of Transport Geography','artigo'),
('2025_JEEM_free_transit_idosos','Vieira, R., <b>Pereira, R.H.M.</b>, Emanuel, L., Alves, P.J.','Journal of Environmental Economics and Management','artigo'),
('2025_JTG_extreme_heat','Liu, L., Li, X., <b>Pereira, R.H.M.</b>, Yan, X.','Journal of Transport Geography','artigo'),
('2025_cities_proximity','Silva, C., Büttner, B., Seisenberger, S. … <b>Pereira, R.H.M.</b> et al.','Cities','artigo'),
('2025_LUP_access_green_areas','Adorno, B.V., <b>Pereira, R.H.M.</b>, Amaral, S.','Landscape and Urban Planning','artigo'),
]}
def fm(d):
    t=(pubdir/d/'index.md').read_text(encoding='utf-8')
    g=lambda k:(re.search(r'^'+k+r':[ \t]*(.*)$',t,re.M) or [None,''])[1].strip().strip('"\'')
    title=g('title'); links=re.findall(r'^- name:\s*(.+)\n\s+url:\s*(.*)$',t,re.M)
    return title,{k:g(k) for k in ['doi','url_pdf','url_preprint','url_code','url_dataset']},[(n.strip().strip('"'),u.strip().strip('"')) for n,u in links]
def item(d,auth,venue,typ):
    title,f,links=fm(d)
    img=next(p.name for p in sorted((pubdir/d).iterdir()) if p.name.startswith('featured'))
    src='../../content/pt/publication/'+urllib.parse.quote(d)+'/'+urllib.parse.quote(img)
    btn=[]
    def a(lbl,u):
        if u: btn.append(f'<a class="btn" href="{html.escape(u)}">{lbl}</a>')
    pdf=f['url_pdf']; pdf=('#' if pdf and not pdf.startswith('http') else pdf)
    a('Preprint',f['url_preprint']); a('PDF',pdf)
    btn.append('<button class="btn" type="button">Citar</button>')
    a('Código',f['url_code']); a('Dados',f['url_dataset'])
    if f['doi']: a('DOI','https://doi.org/'+f['doi'])
    for n,u in links: a(html.escape(n),u)
    return (f'        <li class="pub">\n          <div class="body"><span class="type">{typ}</span>'
            f'<a class="t" href="#">{html.escape(title)}</a>'
            f'<span class="a">{auth} · <i>{venue}</i></span>\n'
            f'            <div class="pub-links">{"".join(btn)}</div></div>\n'
            f'          <a class="thumb" href="#" tabindex="-1" aria-hidden="true"><img src="{src}" alt="" loading="lazy"></a>\n        </li>')
out=[]
for yr,items in P.items():
    out.append(f'    <div class="year-group">\n      <h2>{yr}</h2>\n      <ol class="biblio">\n'+'\n'.join(item(*x) for x in items)+'\n      </ol>\n    </div>\n')
h=mock.read_text(encoding='utf-8')
start=h.index('    <div class="year-group">'); end=h.index('  </div>\n</main>')
mock.write_text(h[:start]+'\n'.join(out)+h[end:],encoding='utf-8'); print('ok')
