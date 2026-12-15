+++
# Atlas hero (AOP Lab redesign). The only active section on the home page.
widget = "aop_hero"
headless = true
active = true
weight = 1

kicker = "Fortaleza · 2019"
title = "Um atlas do acesso às oportunidades nas cidades brasileiras"
lede = "Quantos empregos, escolas e serviços de saúde cada bairro alcança a pé, de bicicleta, de carro ou de transporte público — e quem fica de fora."

[cta]
  url = "mapa/"
  label = "Abrir o mapa interativo"
[cta_alt]
  url = "dados/"
  label = "Baixar os dados"

[map]
  image = "img/maps/fortaleza_jobs.svg"
  title = "Mapa de Fortaleza em 2019: número de empregos acessíveis em até 60 minutos por transporte público, por hexágono. O acesso é maior no Centro e diminui em direção às periferias sul e oeste."
  caption = "Empregos acessíveis em 60 min · transporte público, pico da manhã"
  legend_low = "menos"
  legend_high = "mais"
  source = "Fonte: aopdata (Ipea)"
  origin_label = "Centro"
  origin_note = "502 mil empregos em 60 min"

[advanced]
  css_class = "wg-atlas"
+++
