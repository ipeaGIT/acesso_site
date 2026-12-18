+++
# Atlas hero (AOP Lab redesign). The only active section on the home page.
widget = "aop_hero"
headless = true
active = true
weight = 1

kicker = "Fortaleza · 2019"  # first city; the hero script updates it as cities rotate
title = "An atlas of access to opportunities in Brazilian cities"
lede = "How many jobs, schools and health services each neighbourhood can reach on foot, by bike, by car or by public transport — and who is left out."

[cta]
  url = "mapa/"
  label = "Open the interactive map"
[cta_alt]
  url = "dados/"
  label = "Download the data"

[map]
  caption = "Jobs reachable in 60 min · public transport, morning peak"
  legend_low = "fewer"
  legend_high = "more"
  source = "Source: aopdata (Ipea)"
  origin_label = "Peak access"
  pause_label = "Pause"
  play_label = "Play"
  hold = 4000  # milliseconds each city stays on screen (the ripple takes the first ~1.8 s)
  # Built by quality_reports/mockups/assets/export_cities.R (x, y = peak-access hex in the map's viewBox)
  [[map.cities]]
    name = "Fortaleza"
    image = "img/maps/for_jobs.svg"
    x = 478.3
    y = 257.8
    note = "502k jobs within 60 min"
    title = "Map of Fortaleza in 2019: number of jobs reachable within 60 minutes by public transport, by hexagon. Access is highest at the orange point and falls towards the outskirts."
  [[map.cities]]
    name = "São Paulo"
    image = "img/maps/spo_jobs.svg"
    x = 451.2
    y = 208
    note = "2.8M jobs within 60 min"
    title = "Map of São Paulo in 2019: number of jobs reachable within 60 minutes by public transport, by hexagon. Access is highest at the orange point and falls towards the outskirts."
  [[map.cities]]
    name = "Rio de Janeiro"
    image = "img/maps/rio_jobs.svg"
    x = 790.1
    y = 413.5
    note = "990k jobs within 60 min"
    title = "Map of Rio de Janeiro in 2019: number of jobs reachable within 60 minutes by public transport, by hexagon. Access is highest at the orange point and falls towards the outskirts."
  [[map.cities]]
    name = "Recife"
    image = "img/maps/rec_jobs.svg"
    x = 637.1
    y = 539.8
    note = "349k jobs within 60 min"
    title = "Map of Recife in 2019: number of jobs reachable within 60 minutes by public transport, by hexagon. Access is highest at the orange point and falls towards the outskirts."
  [[map.cities]]
    name = "Curitiba"
    image = "img/maps/cur_jobs.svg"
    x = 537.4
    y = 251.1
    note = "522k jobs within 60 min"
    title = "Map of Curitiba in 2019: number of jobs reachable within 60 minutes by public transport, by hexagon. Access is highest at the orange point and falls towards the outskirts."

[advanced]
  css_class = "wg-atlas"
+++
