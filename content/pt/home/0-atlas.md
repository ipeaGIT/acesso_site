+++
# Atlas hero (AOP Lab redesign). The only active section on the home page.
widget = "aop_hero"
headless = true
active = true
weight = 1

kicker = "Fortaleza · 2019"  # first city; the hero script updates it as cities rotate
title = "Um atlas do acesso às oportunidades nas cidades brasileiras"
lede = "Quantos empregos, escolas e serviços de saúde cada bairro alcança a pé, de bicicleta, de carro ou de transporte público — e quem fica de fora."

[cta]
  url = "mapa/"
  label = "Abrir o mapa interativo"
[cta_alt]
  url = "dados/"
  label = "Baixar os dados"

[map]
  caption = "Empregos acessíveis em 60 min · transporte público, pico da manhã"
  legend_low = "menos"
  legend_high = "mais"
  source = "Fonte: aopdata (Ipea)"
  origin_label = "Maior acesso"
  pause_label = "Pausar"
  play_label = "Continuar"
  hold = 4000  # milissegundos que cada cidade fica na tela (a onda ocupa os primeiros ~1,8 s)
  # Built by quality_reports/mockups/assets/export_cities.R (x, y = peak-access hex in the map's viewBox)
  [[map.cities]]
    name = "Fortaleza"
    image = "img/maps/for_jobs.svg"
    x = 478.3
    y = 257.8
    note = "502 mil empregos em 60 min"
    title = "Mapa de Fortaleza em 2019: número de empregos acessíveis em até 60 minutos por transporte público, por hexágono. O acesso é maior no ponto laranja e diminui em direção às periferias."
  [[map.cities]]
    name = "São Paulo"
    image = "img/maps/spo_jobs.svg"
    x = 451.2
    y = 208
    note = "2,8 milhões de empregos em 60 min"
    title = "Mapa de São Paulo em 2019: número de empregos acessíveis em até 60 minutos por transporte público, por hexágono. O acesso é maior no ponto laranja e diminui em direção às periferias."
  [[map.cities]]
    name = "Rio de Janeiro"
    image = "img/maps/rio_jobs.svg"
    x = 790.1
    y = 413.5
    note = "990 mil empregos em 60 min"
    title = "Mapa de Rio de Janeiro em 2019: número de empregos acessíveis em até 60 minutos por transporte público, por hexágono. O acesso é maior no ponto laranja e diminui em direção às periferias."
  [[map.cities]]
    name = "Recife"
    image = "img/maps/rec_jobs.svg"
    x = 637.1
    y = 539.8
    note = "349 mil empregos em 60 min"
    title = "Mapa de Recife em 2019: número de empregos acessíveis em até 60 minutos por transporte público, por hexágono. O acesso é maior no ponto laranja e diminui em direção às periferias."
  [[map.cities]]
    name = "Curitiba"
    image = "img/maps/cur_jobs.svg"
    x = 537.4
    y = 251.1
    note = "522 mil empregos em 60 min"
    title = "Mapa de Curitiba em 2019: número de empregos acessíveis em até 60 minutos por transporte público, por hexágono. O acesso é maior no ponto laranja e diminui em direção às periferias."

[advanced]
  css_class = "wg-atlas"
+++
