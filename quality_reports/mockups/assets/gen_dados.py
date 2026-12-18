"""Generate the five data-page concept mockups (dados_a..e.html). Mockup only."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
U = "https://www.ipea.gov.br/geobr/aopdata/data/website_data/"
ICON = {
    "walk": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="13" cy="4" r="2"/><path d="M10 21l2-6-2-3 1-5 4 4 3 1M8 12l2-5"/></svg>',
    "bike": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="5.5" cy="17" r="3.5"/><circle cx="18.5" cy="17" r="3.5"/><path d="M5.5 17 9 9h6l3.5 8M9 9l3 8 3-8M8 6h3"/></svg>',
    "bus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="5" y="3" width="14" height="15" rx="2"/><path d="M5 11h14M8 21v-3M16 21v-3"/><circle cx="8.5" cy="14.5" r=".8"/><circle cx="15.5" cy="14.5" r=".8"/></svg>',
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M4 16v-4l2-5h12l2 5v4zM4 16v3M20 16v3M4 12h16"/><circle cx="8" cy="14" r=".8"/><circle cx="16" cy="14" r=".8"/></svg>',
}
DL = '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 4v12m-5-5 5 5 5-5M5 20h14"/></svg>'


def head(title, tag):
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — AOP Lab · mockup</title>
<link rel="stylesheet" href="assets/atlas.css"><link rel="stylesheet" href="assets/dados.css"></head>
<body><span class="concept-tag">{tag}</span>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html"><img class="lockup" src="assets/aop-lab_horizontal-pt_color.svg" width="260" height="81" alt="AOP Lab"><img class="mark" src="assets/aop-lab_mark_color.svg" width="48" alt=""></a>
<nav class="nav"><a href="#">Sobre</a><a href="#">Projetos</a><a href="#">Mapa</a><a href="#" aria-current="page">Dados</a><a href="publicacoes.html">Publicações</a><a href="software.html">Software</a><a href="equipe.html">Equipe</a>
<span class="lang"><b>PT</b> | EN</span><button class="menu-btn" type="button">Menu</button></nav></div></header><main>"""


FOOT = """</main><footer class="site-footer"><div class="wrap">
<img class="mark" src="assets/aop-lab_mark_color.svg" width="56" alt="AOP Lab">
<div class="cols"><div><span>Laboratório</span><a href="#">Sobre</a><a href="#">Equipe</a><a href="#">Contato</a></div>
<div><span>Recursos</span><a href="#">Dados</a><a href="#">Software</a><a href="#">Publicações</a></div>
<div><span>Siga</span><a href="#">GitHub</a><a href="#">Bluesky</a><a href="#">YouTube</a></div></div>
<div class="inst"><img src="../../static/img/logos/logoipea_azul.png" alt="Ipea">Conteúdo sob licença CC BY 4.0</div></div></footer>
<script src="assets/fortaleza.js"></script><script src="assets/atlas.js"></script><script src="assets/dados.js"></script></body></html>"""


def dl(file, label="CSV", cls=""):
    return f'<a class="dl {cls}" href="{U}{file}">{DL} {label}</a>'


def modes(*ks):
    return '<span class="modes">' + "".join(ICON[k] for k in ks) + "</span>"


def pagehead(kicker, h1, lede):
    return f'<section class="page-head"><div class="wrap"><div><p class="kicker">{kicker}</p><h1>{h1}</h1></div><p class="lede" style="max-width:54ch">{lede}</p></div></section>'


LEDE = ("Estimativas anuais de acesso a empregos, saúde, educação e assistência social por modo de transporte, "
        "e a distribuição da população e das atividades em hexágonos H3 nas 20 maiores cidades do Brasil.")

CITES = """<ol class="biblio">
<li><span class="yr">2022</span><div><span class="t">Distribuição espacial de características sociodemográficas e localização de empregos e serviços públicos das vinte maiores cidades do Brasil</span><span class="a"><b>Pereira, R. H. M.</b> et al. · Texto para Discussão 2772, Ipea · <em>dados de população e uso do solo</em></span><div class="pub-links"><a class="btn" href="#">PDF</a><a class="btn" href="#">Citar</a></div></div><span class="type">TD 2772</span></li>
<li><span class="yr">2022</span><div><span class="t">Estimativas de acessibilidade a empregos e serviços públicos via transporte ativo, público e privado nas 20 maiores cidades do Brasil em 2017, 2018, 2019</span><span class="a"><b>Pereira, R. H. M.</b> et al. · Texto para Discussão 2800, Ipea · <em>dados de acessibilidade</em></span><div class="pub-links"><a class="btn" href="#">PDF</a><a class="btn" href="#">Citar</a></div></div><span class="type">TD 2800</span></li></ol>"""


def cite_block(title="Como citar"):
    return f'<section class="block"><div class="wrap"><div class="section-head"><div><p class="kicker">Citação</p><h2>{title}</h2></div><p>Se você usar os dados ou o código do projeto, cite os estudos originais.</p></div>{CITES}</div></section>'


# ---------------------------------------------------------------- A · Matriz
def concept_a():
    yrs = ["2010", "2017", "2018", "2019", "2022"]

    def row(name, sub, icons, cells):
        tds = "".join(f'<td class="y">{c}</td>' for c in cells)
        return f'<tr><td class="ds">{icons}{name}<small>{sub}</small></td>{tds}</tr>'
    na = '<span class="na">—</span>'
    rows = [
        '<tr class="grp"><td colspan="6">Acessibilidade</td></tr>',
        row("A pé e bicicleta", "Empregos, saúde, educação e CRAS em 15–60 min", modes("walk", "bike"),
            [na] + [dl(f"aop_access_active_{y}_v2.csv") for y in (2017, 2018, 2019)] + [na]),
        row("Transporte público", "Pico da manhã · cidades com GTFS", modes("bus"),
            [na] + [dl(f"aop_access_publictransport_{y}_v2.csv") for y in (2017, 2018, 2019)] + [na]),
        row("Automóvel", "Pico da manhã, com congestionamento", modes("car"),
            [na, na, na, dl("aop_access_car_2019_v2.csv"), na]),
        '<tr class="grp"><td colspan="6">Território</td></tr>',
        row("Uso do solo", "Empregos, estabelecimentos de saúde, escolas e CRAS por hexágono", "",
            [na] + [dl(f"aop_landuse_{y}_v2.csv") for y in (2017, 2018, 2019)] + [na]),
        row("População", "Censo: população por cor, sexo, idade e renda", "",
            [dl("aop_population_2010_v2.csv"), na, na, na, '<span class="soon">em breve</span>']),
        '<tr><td class="ds">Grade espacial H3<small>Hexágonos de resolução 9 (~357 m) · une todas as tabelas por <code>id_hex</code></small></td><td colspan="5" style="text-align:center">'
        + dl("aop_hex_grid_v2.gpkg", "GeoPackage") + ' <span class="sub-k" style="margin-left:10px">abre no QGIS e ArcGIS</span></td></tr>',
    ]
    th = "".join(f'<th class="y">{y}</th>' for y in yrs)
    body = f"""{pagehead("Dados abertos · versão 2", "Dados do AOP", LEDE)}
<div class="wrap">
<div class="ways">
<div><p class="n">01 · Nesta página</p><h3>Baixe os arquivos</h3><p>CSV por tema e ano, para todas as cidades. A grade H3 em GeoPackage.</p></div>
<div><p class="n">02 · R e Python</p><h3>Use o pacote aopdata</h3><p>Filtre por cidade, modo e ano direto no código, já com geometria.</p><a href="#">ipea.github.io/aopdata</a></div>
<div><p class="n">03 · Documentação</p><h3>Entenda as variáveis</h3><p>Dicionário completo e o código que gerou os dados.</p><a href="#">Dicionário</a> · <a href="#">GitHub</a></div>
</div>
<table class="matrix"><thead><tr><th>Conjunto de dados</th>{th}</tr></thead><tbody>{''.join(rows)}</tbody></table>
<p class="mono" style="font-size:13px;color:var(--muted);margin:18px 0 64px">Cada arquivo cobre as 20 cidades · codificação UTF-8 · separador vírgula</p>
</div>{cite_block()}"""
    return head("Dados · A Matriz", "A · Matriz") + body + FOOT


# ---------------------------------------------------------------- B · Pranchas
def concept_b():
    def plate(n, title, var, text, vars_, years):
        return f"""<article class="dplate"><svg data-map="{var}" data-gap="1.2" role="img" aria-label="Mapa de Fortaleza"></svg>
<div><p class="num">Prancha {n}</p><h2>{title}</h2><p>{text}</p><div class="vars">{vars_}</div><div class="years">{years}</div></div></article>"""
    acc = ('<span class="lab">' + modes("walk", "bike") + ' A pé e bicicleta</span>' + "".join(dl(f"aop_access_active_{y}_v2.csv", str(y)) for y in (2017, 2018, 2019))
           + '<span class="lab">' + modes("bus") + ' Transporte público</span>' + "".join(dl(f"aop_access_publictransport_{y}_v2.csv", str(y)) for y in (2017, 2018, 2019))
           + '<span class="lab">' + modes("car") + ' Automóvel</span>' + dl("aop_access_car_2019_v2.csv", "2019"))
    plates = "".join([
        plate("01", "Acessibilidade", "jobs", "Quantas oportunidades cada hexágono alcança, e em quanto tempo, a pé, de bicicleta, de transporte público e de carro.",
              "CMA · oportunidades acessíveis em 15–120 min<br>TMI · tempo até a oportunidade mais próxima", acc),
        plate("02", "Uso do solo", "school", "Onde estão os empregos formais, estabelecimentos de saúde, escolas e centros de assistência social.",
              "T · empregos por escolaridade<br>S · E · M · C · saúde, escolas, matrículas, CRAS",
              "".join(dl(f"aop_landuse_{y}_v2.csv", str(y)) for y in (2017, 2018, 2019))),
        plate("03", "População", "income", "Quem mora em cada hexágono: população por cor, sexo e idade, e renda domiciliar per capita.",
              "P · população por grupo<br>R · renda per capita, quintil e decil",
              dl("aop_population_2010_v2.csv", "2010") + ' <span class="soon">2022 em breve</span>'),
        plate("04", "Grade espacial H3", "grid", "Os hexágonos de resolução 9 que unem todas as tabelas pela chave <code>id_hex</code>.",
              "id_hex · abbrev_muni · name_muni · code_muni", dl("aop_hex_grid_v2.gpkg", "GeoPackage")),
    ])
    body = f"""{pagehead("Dados abertos · 4 pranchas", "Dados do AOP", LEDE)}
<div class="wrap"><div class="dplates">{plates}</div>
<div class="pkgband"><img src="assets/aopdata_logo.png" alt="aopdata"><div><h3 style="margin-bottom:6px">Prefere código? Use o pacote aopdata</h3>
<p style="margin:0 0 8px;font-size:15px">Os mesmos dados, filtrados por cidade, modo e ano, já com geometria.</p><code>install.packages("aopdata")</code> &nbsp; <code>pip install aopdata</code></div>
<div style="display:grid;gap:8px"><a class="dl solid" href="#">Documentação</a><a class="dl" href="#">Dicionário de variáveis</a><a class="dl" href="#">Código no GitHub</a></div></div>
<p class="mono" style="font-size:12.5px;color:var(--muted);margin:12px 0 56px">Mapas: Fortaleza, 2019 — ilustrativos.</p></div>{cite_block()}"""
    return head("Dados · B Pranchas", "B · Pranchas") + body + FOOT


# ---------------------------------------------------------------- C · Pacote primeiro
def concept_c():
    code = """<span class="c"># instale uma vez</span>
<span class="f">install.packages</span>(<span class="s">"aopdata"</span>)
<span class="f">library</span>(aopdata)

<span class="c"># acesso a empregos por transporte público, Fortaleza 2019</span>
df <- <span class="f">read_access</span>(
  city     = <span class="s">"Fortaleza"</span>,
  mode     = <span class="s">"public_transport"</span>,
  year     = 2019,
  geometry = TRUE
)

<span class="f">plot</span>(df[<span class="s">"CMATT60"</span>])"""
    fns = [
        ("read_access()", "Acessibilidade a empregos, saúde, educação e CRAS por modo", "aop_access_active_{y}_v2.csv", (2017, 2018, 2019), "+ TP 2017–19 · carro 2019"),
        ("read_landuse()", "Empregos, saúde, escolas e CRAS por hexágono", "aop_landuse_{y}_v2.csv", (2017, 2018, 2019), ""),
        ("read_population()", "População por cor, sexo, idade e renda (Censo)", "aop_population_{y}_v2.csv", (2010,), "2022 em breve"),
        ("read_grid()", "Grade H3 resolução 9 com geometria", None, (), ""),
    ]
    rows = ""
    for f, d, pat, ys, extra in fns:
        links = " ".join(f'<a href="{U}{pat.format(y=y)}">{y}</a>' for y in ys) if pat else f'<a href="{U}aop_hex_grid_v2.gpkg">.gpkg</a>'
        rows += f'<tr><td>{f}</td><td>{d}</td><td class="yrs">{links} <span class="sub-k">{extra}</span></td></tr>'
    body = f"""{pagehead("Dados abertos · R e Python", "Dados do AOP em três linhas de código", LEDE)}
<div class="wrap"><div class="split">
<div><div class="code"><div class="tabs"><span class="on">R</span><span>Python</span><span>CSV</span></div><pre>{code}</pre></div>
<p style="font-size:14.5px;margin:14px 0 0">Cidades: <span class="codeline">"all"</span> ou nomes/siglas · modos: <span class="codeline">walk</span> <span class="codeline">bicycle</span> <span class="codeline">public_transport</span> <span class="codeline">car</span></p></div>
<figure class="map" style="margin:0"><svg data-map="jobs" role="img" aria-label="Resultado do exemplo"></svg><figcaption><span>Resultado do exemplo · CMATT60</span><span class="legend"><i style="background:#F1EDE4"></i><i style="background:#DCE3E6"></i><i style="background:#BFCBD1"></i><i style="background:#8FA5B1"></i><i style="background:#4D6D7E"></i><i style="background:#003049"></i></span></figcaption></figure>
</div></div>
<section class="block" style="margin-top:56px"><div class="wrap"><div class="section-head"><div><p class="kicker">Funções</p><h2>O que o pacote traz</h2></div><p>Cada função tem um arquivo correspondente para quem prefere baixar direto. <a href="#">Dicionário de variáveis</a> · <a href="#">Documentação completa</a></p></div>
<table class="fn"><thead><tr><th>Função</th><th>Conteúdo</th><th>Arquivo direto (CSV, todas as cidades)</th></tr></thead><tbody>{rows}</tbody></table></div></section>
{cite_block()}"""
    return head("Dados · C Pacote primeiro", "C · Pacote primeiro") + body + FOOT


# ---------------------------------------------------------------- D · Seletor
def concept_d():
    body = f"""{pagehead("Dados abertos · baixar", "Monte o seu arquivo", "Escolha o tema, o ano e o modo de transporte. O arquivo cobre as 20 cidades; o mesmo recorte sai em uma linha de R.")}
<div class="wrap"><div class="builder">
<div class="steps">
<div class="step"><div class="h"><b>1</b><span>Tema</span></div><div class="opts" data-toggle-group>
<button class="opt" type="button" aria-pressed="true"><svg data-map="jobs" data-gap="0.6"></svg>Acessibilidade<small>2017–2019</small></button>
<button class="opt" type="button" aria-pressed="false"><svg data-map="school" data-gap="0.6"></svg>Uso do solo<small>2017–2019</small></button>
<button class="opt" type="button" aria-pressed="false"><svg data-map="income" data-gap="0.6"></svg>População<small>2010</small></button>
<button class="opt" type="button" aria-pressed="false"><svg data-map="grid" data-gap="0.6"></svg>Grade H3<small>GeoPackage</small></button></div></div>
<div class="step"><div class="h"><b>2</b><span>Modo de transporte</span></div><div class="pills" data-toggle-group>
<button class="pill" type="button" aria-pressed="false">{ICON['walk']}{ICON['bike']} A pé e bicicleta</button>
<button class="pill" type="button" aria-pressed="true">{ICON['bus']} Transporte público</button>
<button class="pill" type="button" aria-pressed="false">{ICON['car']} Automóvel</button></div></div>
<div class="step"><div class="h"><b>3</b><span>Ano</span></div><div class="pills" data-toggle-group>
<button class="pill" type="button" aria-pressed="false">2017</button><button class="pill" type="button" aria-pressed="false">2018</button><button class="pill" type="button" aria-pressed="true">2019</button></div>
<p class="hint">Automóvel só tem 2019.</p></div>
</div>
<div class="result"><p class="kicker" style="margin:0">Seu arquivo</p>
<div class="fname">aop_access_publictransport_2019_v2.csv</div>
<dl class="kv"><dt>Conteúdo</dt><dd>Acesso por transporte público, pico da manhã</dd><dt>Cobertura</dt><dd>Cidades com GTFS</dd><dt>Formato</dt><dd>CSV · junte à grade H3 por <code>id_hex</code></dd></dl>
<a class="dl solid big" href="#">{DL} Baixar CSV</a>
<div><p class="kicker" style="margin-bottom:6px">O mesmo no R</p><div class="snippet">read_access(city = "all",<br>&nbsp; mode = "public_transport", year = 2019)</div></div>
<p style="font-size:14px;margin:0"><a href="#">Dicionário de variáveis</a> · <a href="#">Código no GitHub</a></p></div>
</div>
<details class="allfiles" style="margin-top:40px"><summary>Ver todos os 12 arquivos em lista</summary></details>
</div>{cite_block()}"""
    return head("Dados · D Seletor", "D · Seletor") + body + FOOT


# ---------------------------------------------------------------- E · Ficha técnica
def concept_e():
    files = [
        ("aop_access_active_{}_v2.csv", "Acessibilidade", "A pé e bicicleta", "2017 · 2018 · 2019"),
        ("aop_access_publictransport_{}_v2.csv", "Acessibilidade", "Transporte público", "2017 · 2018 · 2019"),
        ("aop_access_car_2019_v2.csv", "Acessibilidade", "Automóvel", "2019"),
        ("aop_landuse_{}_v2.csv", "Uso do solo", "—", "2017 · 2018 · 2019"),
        ("aop_population_2010_v2.csv", "População", "—", "2010 · <span class='soon'>2022 em breve</span>"),
        ("aop_hex_grid_v2.gpkg", "Grade H3", "—", "—"),
    ]
    frows = ""
    for f, t, m, y in files:
        if "{}" in f:
            links = " ".join(dl(f.format(yy), yy) for yy in ("2017", "2018", "2019"))
            name = f.replace("{}", "<i>ano</i>")
        else:
            links = dl(f, "GPKG" if f.endswith("gpkg") else "CSV")
            name = f
        frows += f'<tr><td class="f">{name}</td><td>{t}</td><td>{m}</td><td class="r">{links}</td></tr>'
    dic = [("id_hex", "Identificador do hexágono H3 (resolução 9)"), ("P001", "População total"), ("R003", "Decil de renda domiciliar per capita"),
           ("T001", "Total de empregos formais"), ("CMATT60", "Empregos acessíveis em até 60 minutos"), ("TMISB", "Tempo até o estabelecimento de saúde de baixa complexidade mais próximo")]
    drows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in dic)
    cities = ["Belém", "Belo Horizonte", "Brasília", "Campinas", "Campo Grande", "Curitiba", "Duque de Caxias", "Fortaleza", "Goiânia", "Guarulhos",
              "Maceió", "Manaus", "Natal", "Porto Alegre", "Recife", "Rio de Janeiro", "Salvador", "São Gonçalo", "São Luís", "São Paulo"]
    bib = """@techreport{pereira2022acesso,
  title  = {Estimativas de acessibilidade a empregos e serviços
            públicos via transporte ativo, público e privado ...},
  author = {Pereira, Rafael H. M. and others},
  year   = {2022},
  institution = {Ipea}, type = {Texto para Discussão}, number = {2800}
}"""
    body = f"""{pagehead("Ficha técnica · versão 2", "Dados do AOP", LEDE)}
<div class="wrap"><div class="sheet">
<nav class="toc"><p>Nesta página</p><a class="on" href="#">1 Visão geral</a><a href="#">2 Arquivos</a><a href="#">3 Variáveis</a><a href="#">4 Como citar</a>
<div style="margin-top:24px;display:grid;gap:8px"><a class="dl solid" href="#" style="border-left:0">{DL} Baixar tudo (.zip)</a><a class="dl" href="#" style="border-left:0">Pacote aopdata</a></div></nav>
<div>
<section><h2><span class="n">1</span>Visão geral</h2><div class="facts">
<dl class="kv"><dt>Cobertura</dt><dd>20 maiores cidades do Brasil</dd><dt>Unidade</dt><dd>Hexágono H3, resolução 9 (~357 m)</dd><dt>Anos</dt><dd>2017, 2018, 2019 · população 2010</dd><dt>Modos</dt><dd>A pé, bicicleta, transporte público, automóvel</dd><dt>Formatos</dt><dd>CSV, GeoPackage · R e Python</dd><dt>Licença</dt><dd>CC BY 4.0</dd></dl>
<div><svg data-map="grid" data-gap="0.8" style="width:100%;height:auto" role="img"></svg><div class="chips" style="margin-top:12px">{''.join(f'<span>{c}</span>' for c in cities)}</div></div></div></section>
<section><h2><span class="n">2</span>Arquivos</h2><table class="files"><thead><tr><th>Arquivo</th><th>Tema</th><th>Modo</th><th style="text-align:right">Baixar</th></tr></thead><tbody>{frows}</tbody></table></section>
<section><h2><span class="n">3</span>Variáveis</h2><table class="files dict"><tbody>{drows}</tbody></table><p style="font-size:15px;margin-top:14px"><a href="#">Dicionário completo (PT)</a> · <a href="#">Data dictionary (EN)</a></p></section>
<section><h2><span class="n">4</span>Como citar</h2>
<p class="cite"><b>Acessibilidade:</b> Pereira, R. H. M. et al. (2022). Estimativas de acessibilidade a empregos e serviços públicos… <em>Texto para Discussão 2800</em>. Ipea.</p>
<p class="cite"><b>População e uso do solo:</b> Pereira, R. H. M. et al. (2022). Distribuição espacial de características sociodemográficas… <em>Texto para Discussão 2772</em>. Ipea.</p>
<div class="bib">{bib}</div></section>
</div></div></div>"""
    return head("Dados · E Ficha técnica", "E · Ficha técnica") + body + FOOT


# ---------------------------------------------------------------- D2 · Seletor com lista de anos
def concept_d2():
    body = f"""{pagehead("Dados abertos · baixar", "Monte o seu arquivo", "Escolha o tema, o modo e o ano. Cada arquivo cobre todas as cidades; o mesmo recorte sai em uma linha de R ou Python.")}
<div class="wrap"><p class="example-note" id="example" hidden>Exemplo ilustrativo: anos futuros simulados para mostrar como a lista cresce.</p><div class="builder">
<div class="steps">
<div class="step"><div class="h"><b>1</b><span>Tema</span></div><div class="opts">
<button class="opt" type="button" data-theme="access"><svg data-map="jobs" data-gap="0.6"></svg>Acessibilidade<small></small></button>
<button class="opt" type="button" data-theme="landuse"><svg data-map="school" data-gap="0.6"></svg>Uso do solo<small></small></button>
<button class="opt" type="button" data-theme="pop"><svg data-map="income" data-gap="0.6"></svg>População<small></small></button>
<button class="opt" type="button" data-theme="grid"><svg data-map="grid" data-gap="0.6"></svg>Grade H3<small></small></button></div></div>
<div class="step" id="step-mode"><div class="h"><b>2</b><span>Modo de transporte</span></div><div class="pills">
<button class="pill" type="button" data-mode="active">{ICON['walk']}{ICON['bike']} A pé e bicicleta</button>
<button class="pill" type="button" data-mode="pt">{ICON['bus']} Transporte público</button>
<button class="pill" type="button" data-mode="car">{ICON['car']} Automóvel</button></div></div>
<div class="step" id="step-year"><div class="h"><b class="n">3</b><span>Ano</span></div><div class="yrow">
<label class="yearsel"><span class="sr-only" style="position:absolute;left:-9999px">Ano</span><select id="year"></select><div class="fake-list" id="fake" hidden></div></label>
<p class="hint" id="year-hint"></p></div></div>
</div>
<div class="result"><p class="kicker" style="margin:0">Seu arquivo</p>
<div class="fname" id="fname"></div>
<dl class="kv"><dt>Conteúdo</dt><dd id="what"></dd><dt>Cobertura</dt><dd id="cov"></dd><dt>Formato</dt><dd id="fmt"></dd></dl>
<a class="dl solid big" id="dl" href="#">{DL} <span>Baixar CSV</span></a>
<div><p class="kicker" style="margin-bottom:6px">O mesmo no R · pacote aopdata</p><div class="snippet" id="snip"></div></div>
<p style="font-size:14px;margin:0"><a href="#">Dicionário de variáveis</a> · <a href="#">Documentação do aopdata</a> · <a href="#">Código no GitHub</a></p></div>
</div>
<details class="allfiles" style="margin-top:40px" open><summary id="allsum">Ver todos os arquivos</summary><table class="flist"><tbody id="flist"></tbody></table></details>
</div>{cite_block()}"""
    return (head("Dados · D Seletor v2", "D · Seletor v2") + body + FOOT).replace('<script src="assets/dados.js"></script>', '<script src="assets/dados.js"></script><script src="assets/dados_d2.js"></script><script>if(location.search.includes("open"))document.getElementById("fake").hidden=false;</script>')


for key, fn in zip("abcde", [concept_a, concept_b, concept_c, concept_d, concept_e]):
    (OUT / f"dados_{key}.html").write_text(fn(), encoding="utf-8")
    print("wrote", f"dados_{key}.html")

(OUT / "dados_d2.html").write_text(concept_d2(), encoding="utf-8")
print("wrote dados_d2.html")
